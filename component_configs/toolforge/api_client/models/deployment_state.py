from enum import StrEnum


class DeploymentState(StrEnum):
    CANCELLED = "cancelled"
    CANCELLING = "cancelling"
    FAILED = "failed"
    PENDING = "pending"
    RUNNING = "running"
    SUCCESSFUL = "successful"
    TIMED_OUT = "timed_out"

    def __str__(self) -> str:
        return str(self.value)
