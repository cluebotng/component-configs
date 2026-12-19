from enum import StrEnum


class DeploymentRunState(StrEnum):
    FAILED = "failed"
    PENDING = "pending"
    SKIPPED = "skipped"
    SUCCESSFUL = "successful"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
