import base64
import struct
from typing import Any, ClassVar

import javaobj


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    ACCOUNT_MANAGER_RESPONSE: ClassVar["OperationResponse"]
    NO_USER_INCORRECT_PASSWORD_RESPONSE: ClassVar["OperationResponse"]
    UNDEFINED_ERROR_RESPONSE: ClassVar["OperationResponse"]
    NOT_LOGGED_RESPONSE: ClassVar["OperationResponse"]
    INCORRECT_SESSION_RESPONSE: ClassVar["OperationResponse"]
    SUCCEED_RESPONSE: ClassVar["OperationResponse"]
    NO_MONEY_RESPONSE: ClassVar["OperationResponse"]
    ENCODING_ERROR_RESPONSE: ClassVar["OperationResponse"]
    ALREADY_INITIATED_RESPONSE: ClassVar["OperationResponse"]
    NULL_ARGUMENT_EXCEPTION: ClassVar["OperationResponse"]
    CONNECTION_ERROR_RESPONSE: ClassVar["OperationResponse"]

    def __init__(self, code: int, body: Any = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        result = str(self.code)
        if self.body is None:
            return result
        if isinstance(self.body, OperationResponse):
            return result + "|3|" + self.body.to_result_string()
        if isinstance(self.body, str):
            return result + "|1|" + self.body
        return result + "|2|" + self._response_to_string(self.body)

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        try:
            parts = string.split("|", 2)
            code = int(parts[0])
            if len(parts) == 1 and code >= 0:
                return cls(code)
            return cls(code, cls._body_from_parts(parts))
        except (ValueError, RuntimeError):
            return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _body_from_parts(cls, parts: list[str]) -> Any:
        if len(parts) != 3:
            raise ValueError("Missing response mode or payload")
        mode = int(parts[1])
        payload = parts[2]
        if mode == 1:
            return payload
        if mode == 2:
            return cls._response_from_string(payload)
        if mode == 3:
            return cls.from_string(payload)
        raise ValueError("Unknown response mode")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        result = self.code_to_error_message(self.code)
        if self.body is not None:
            result += f"[{self.body}]"
        return result

    @staticmethod
    def _response_to_string(obj: Any) -> str:
        # Mode 2 is a Java ObjectOutputStream payload, as used by the server.
        java_types = {
            bool: ("java.lang.Boolean", -3665804199014368530, "Z", ">?"),
            int: ("java.lang.Long", 4290774380558885855, "J", ">q"),
            float: ("java.lang.Double", -9172774392245257468, "D", ">d"),
        }
        try:
            name, serial_version, field_type, packing = java_types[type(obj)]
            descriptor = OperationResponse._class_descriptor(
                name, serial_version, field_type
            )
            superclass = b"\x70"
            if type(obj) is not bool:
                superclass = (
                    OperationResponse._class_descriptor(
                        "java.lang.Number", -8742448824652078965
                    )
                    + b"\x70"
                )
            serialized = (
                b"\xac\xed\x00\x05\x73"
                + descriptor
                + superclass
                + struct.pack(packing, obj)
            )
            return base64.b64encode(serialized).decode("ascii")
        except (KeyError, OverflowError, struct.error) as error:
            raise RuntimeError("Unsupported Java primitive payload") from error

    @staticmethod
    def _class_descriptor(
        name: str, serial_version: int, field_type: str = ""
    ) -> bytes:
        encoded_name = name.encode("ascii")
        descriptor = (
            b"\x72"
            + struct.pack(">H", len(encoded_name))
            + encoded_name
            + struct.pack(">qBH", serial_version, 2, bool(field_type))
        )
        if field_type:
            descriptor += field_type.encode("ascii") + b"\x00\x05value"
        return descriptor + b"\x78"

    @staticmethod
    def _response_from_string(string: str) -> Any:
        try:
            data = base64.b64decode(string, validate=True)
            java_object = javaobj.loads(data)
            return java_object.value
        except Exception as error:
            raise RuntimeError("Invalid Java response payload") from error


OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
    OperationResponse.ALREADY_LOGGED
)
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
    OperationResponse.NO_USER_INCORRECT_PASSWORD
)
OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
    OperationResponse.UNDEFINED_ERROR
)
OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED)
OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY)
OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
    OperationResponse.ENCODING_ERROR
)
OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
    OperationResponse.ALREADY_INITIATED
)
OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
    OperationResponse.NULL_ARGUMENT
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
