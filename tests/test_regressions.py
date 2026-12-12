import math
from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient


@pytest.mark.parametrize(
    "method_name,arguments,endpoint,payload",
    [
        (
            "register",
            ("user", "credential"),
            "/register",
            {"login": "user", "password": "credential"},
        ),
        (
            "login",
            ("user", "credential"),
            "/login",
            {"login": "user", "password": "credential"},
        ),
        ("logout", ("user", 42), "/account/logout", {"login": "user", "session": 42}),
        (
            "get_balance",
            ("user", 42),
            "/account/balance",
            {"login": "user", "session": 42},
        ),
        (
            "deposit",
            ("user", 42, 12.5),
            "/account/deposit",
            {"login": "user", "session": 42, "amount": 12.5},
        ),
        (
            "withdraw",
            ("user", 42, 12.5),
            "/account/withdraw",
            {"login": "user", "session": 42, "amount": 12.5},
        ),
    ],
)
def test_api_requests_parse_success_and_use_bounded_verified_transport(
    method_name, arguments, endpoint, payload
):
    response = Mock(text="0|1|accepted")
    with patch("ru.hse.client.ApiClient.requests.post", return_value=response) as post:
        result = getattr(ApiClient("https://example.invalid"), method_name)(*arguments)

    assert result.code == OperationResponse.SUCCEED
    assert result.body == "accepted"
    post.assert_called_once()
    assert post.call_args.args[0] == "https://example.invalid" + endpoint
    assert post.call_args.kwargs["json"] == payload
    timeout = post.call_args.kwargs["timeout"]
    assert isinstance(timeout, (int, float))
    assert math.isfinite(timeout) and 0 < timeout <= 60
    assert post.call_args.kwargs.get("verify", True) is True
    response.raise_for_status.assert_called_once()


@pytest.mark.parametrize(
    "error,expected_code",
    [
        (requests.ConnectionError("offline"), OperationResponse.CONNECTION_ERROR),
        (requests.HTTPError("HTTP 500"), OperationResponse.UNDEFINED_ERROR),
    ],
)
def test_api_request_error_codes_are_preserved(error, expected_code):
    with patch("ru.hse.client.ApiClient.requests.post", side_effect=error):
        result = ApiClient("https://example.invalid").login("user", "credential")
    assert result.code == expected_code
    assert str(error) in result.body


def test_deposit_amount_keyword_remains_supported():
    response = Mock(text="0")
    with patch("ru.hse.client.ApiClient.requests.post", return_value=response) as post:
        result = ApiClient("https://example.invalid").deposit("user", 42, amount=12.5)
    assert result.code == OperationResponse.SUCCEED
    assert post.call_args.kwargs["json"]["amount"] == 12.5


@pytest.mark.parametrize("host", ["localhost;echo injected", "-c", "localhost\nother"])
def test_ping_rejects_host_injection_before_starting_process(host):
    client = ApiClient("https://example.invalid")
    with (
        patch("ru.hse.client.ApiClient.subprocess.run") as run,
        patch("ru.hse.client.ApiClient.subprocess.Popen") as popen,
    ):
        assert client.ping(host, 1) is False
        with pytest.raises(ValueError):
            client.ping_server(host)
    run.assert_not_called()
    popen.assert_not_called()


def test_ping_uses_retry_count_with_bounded_argument_list():
    with (
        patch("ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"),
        patch("ru.hse.client.ApiClient.platform.system", return_value="Linux"),
        patch(
            "ru.hse.client.ApiClient.subprocess.run", return_value=Mock(returncode=0)
        ) as run,
    ):
        assert ApiClient("https://example.invalid").ping("127.0.0.1", 2) is True
    assert run.call_args.args[0] == ["/usr/bin/ping", "-c", "2", "127.0.0.1"]
    assert run.call_args.kwargs.get("shell", False) is False
    assert run.call_args.kwargs["timeout"] == 10.0


def test_response_string_with_body():
    assert (
        str(OperationResponse(OperationResponse.SUCCEED, "balance"))
        == "SUCCEED[balance]"
    )


@pytest.mark.parametrize(
    "body",
    [
        None,
        "",
        "message|with|pipes",
        True,
        False,
        0,
        -7,
        42,
        2**40,
        -(2**63),
        2**63 - 1,
        1.5,
        -0.25,
    ],
)
def test_response_wire_roundtrip(body):
    original = OperationResponse(OperationResponse.SUCCEED, body)
    decoded = OperationResponse.from_string(original.to_result_string())
    assert decoded.code == original.code
    assert decoded.body == body
    assert type(decoded.body) is type(body)


@pytest.mark.parametrize(
    "wire,expected",
    [
        # ObjectOutputStream payloads for Integer(42), Long(42), and Double(1.5).
        (
            "rO0ABXNyABFqYXZhLmxhbmcuSW50ZWdlchLioKT3gYc4AgABSQAFdmFsdWV4cgAQamF2YS5sYW5nLk51bWJlcoaslR0LlOCLAgAAeHAAAAAq",
            42,
        ),
        (
            "rO0ABXNyAA5qYXZhLmxhbmcuTG9uZzuL5JDMjyPfAgABSgAFdmFsdWV4cgAQamF2YS5sYW5nLk51bWJlcoaslR0LlOCLAgAAeHAAAAAAAAAAKg==",
            42,
        ),
        (
            "rO0ABXNyABBqYXZhLmxhbmcuRG91YmxlgLPCSilr+wQCAAFEAAV2YWx1ZXhyABBqYXZhLmxhbmcuTnVtYmVyhqyVHQuU4IsCAAB4cD/4AAAAAAAA",
            1.5,
        ),
    ],
)
def test_java_numeric_wire_fixtures(wire, expected):
    result = OperationResponse.from_string("0|2|" + wire)
    assert result.code == OperationResponse.SUCCEED
    assert result.body == expected
    assert type(result.body) is type(expected)


def test_nested_response_wire_roundtrip():
    original = OperationResponse(
        OperationResponse.NO_MONEY, OperationResponse(0, "balance|50")
    )
    decoded = OperationResponse.from_string(original.to_result_string())
    assert decoded.code == OperationResponse.NO_MONEY
    assert isinstance(decoded.body, OperationResponse)
    assert decoded.body.code == OperationResponse.SUCCEED
    assert decoded.body.body == "balance|50"


@pytest.mark.parametrize(
    "wire", ["invalid", "-1", "0|2|not base64", "0|99|payload", "0|2", "0|"]
)
def test_invalid_response_preserves_original_diagnostic(wire):
    result = OperationResponse.from_string(wire)
    assert result.code == OperationResponse.UNDEFINED_ERROR
    assert result.body == wire
