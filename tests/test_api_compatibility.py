from inspect import signature
from unittest.mock import patch

import pytest

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.client.ApiClient import ApiClient


@pytest.mark.parametrize(
    ("args", "kwargs"),
    [((0.0,), {}), ((), {"amount": 0.0}), ((), {"balance": 0.0})],
)
def test_deposit_amount_aliases(args, kwargs):
    client = ApiClient("http://localhost")
    with patch.object(client, "_post") as post:
        assert client.deposit("bob", 1, *args, **kwargs) is post.return_value
        post.assert_called_once_with(
            "/account/deposit", {"login": "bob", "session": 1, "amount": 0.0}
        )


@pytest.mark.parametrize(
    ("args", "kwargs"),
    [((), {}), ((1.0,), {"amount": 2.0}), ((), {"amount": 2.0, "balance": 1.0})],
)
def test_missing_or_conflicting_amounts(args, kwargs):
    client = ApiClient("http://localhost")
    with patch.object(client, "_post") as post:
        with pytest.raises(TypeError):
            client.deposit("bob", 1, *args, **kwargs)
        post.assert_not_called()


def test_original_abstract_keyword():
    signature(IAccountDataSource.deposit).bind(object(), "bob", 1, balance=0.0)
