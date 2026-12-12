from ru.hse.OperationResponse import OperationResponse


def test_java_character_is_read_as_a_string():
    # ObjectOutputStream.writeObject(Character.valueOf('A')) on OpenJDK 25.
    payload = "rO0ABXNyABNqYXZhLmxhbmcuQ2hhcmFjdGVyNItH2WsaJngCAAFDAAV2YWx1ZXhwAEE="
    response = OperationResponse.from_string(f"0|2|{payload}")
    assert response.code == OperationResponse.SUCCEED
    assert response.body == "A"
