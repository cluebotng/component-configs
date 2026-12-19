from enum import StrEnum


class BuildsBuildStatus(StrEnum):
    BUILD_CANCELLED = "BUILD_CANCELLED"
    BUILD_FAILURE = "BUILD_FAILURE"
    BUILD_PENDING = "BUILD_PENDING"
    BUILD_RUNNING = "BUILD_RUNNING"
    BUILD_SUCCESS = "BUILD_SUCCESS"
    BUILD_TIMEOUT = "BUILD_TIMEOUT"
    BUILD_UNKNOWN = "BUILD_UNKNOWN"

    def __str__(self) -> str:
        return str(self.value)
