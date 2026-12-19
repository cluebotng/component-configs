from enum import StrEnum


class DeploymentBuildState(StrEnum):
    CANCELLED = "cancelled"
    FAILED = "failed"
    PENDING = "pending"
    RUNNING = "running"
    SKIPPED = "skipped"
    SUCCESSFUL = "successful"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
