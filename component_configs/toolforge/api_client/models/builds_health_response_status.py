from enum import StrEnum


class BuildsHealthResponseStatus(StrEnum):
    ERROR = "ERROR"
    OK = "OK"

    def __str__(self) -> str:
        return str(self.value)
