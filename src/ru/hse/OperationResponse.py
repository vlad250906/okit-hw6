from __future__ import annotations

import base64
import struct

# Заголовки ObjectOutputStream для Long(0) и Double(0.0) без 8 байт значения.
_LONG = base64.b64decode(
    "rO0ABXNyAA5qYXZhLmxhbmcuTG9uZzuL5JDMjyPfAgABSgAFdmFsdWV4cgAQ"
    "amF2YS5sYW5nLk51bWJlcoaslR0LlOCLAgAAeHAAAAAAAAAAAA=="
)[:-8]
_DOUBLE = base64.b64decode(
    "rO0ABXNyABBqYXZhLmxhbmcuRG91YmxlgLPCSilr+wQCAAFEAAV2YWx1ZXhy"
    "ABBqYXZhLmxhbmcuTnVtYmVyhqyVHQuU4IsCAAB4cAAAAAAAAAAA"
)[:-8]


def _encode_number(value: object) -> str:
    if type(value) is int:
        data = _LONG + struct.pack(">q", value)
    elif isinstance(value, float):
        data = _DOUBLE + struct.pack(">d", value)
    else:
        raise TypeError("Expected a Java Long or Double")
    return base64.b64encode(data).decode("ascii")


def _decode_number(payload: str) -> int | float:
    data = base64.b64decode(payload, validate=True)
    header, value = data[:-8], data[-8:]
    if header == _LONG:
        return int.from_bytes(value, "big", signed=True)
    if header == _DOUBLE:
        return struct.unpack(">d", value)[0]
    raise ValueError("Invalid Java number")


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

    def __init__(self, code: int, body: object = None) -> None:
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        return f"{self.code}|2|{_encode_number(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> OperationResponse:
        try:
            head, separator, tail = string.partition("|")
            code = int(head)
            if code < 0:
                raise ValueError("Negative response code")
            if not separator:
                return cls(code)
            mode, payload = tail.split("|", 1)
            return cls(code, cls._parse_body(mode, payload))
        except (ValueError, RecursionError):
            return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _parse_body(cls, mode: str, payload: str) -> object:
        if mode == "1":
            return payload
        if mode == "2":
            return _decode_number(payload)
        if mode == "3":
            return cls.from_string(payload)
        raise ValueError("Unknown response type")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONSE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEY ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        return message if self.body is None else f"{message}[{self.body}]"
