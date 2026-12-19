from enum import StrEnum


class JobsHealthCheckType(StrEnum):
    HTTP = "http"
    SCRIPT = "script"

    def __str__(self) -> str:
        return str(self.value)
