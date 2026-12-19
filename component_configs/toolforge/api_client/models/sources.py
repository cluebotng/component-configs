from enum import StrEnum


class Sources(StrEnum):
    DEPLOYMENTS = "deployments"
    JOBS = "jobs"
    RUN_LOGS = "run-logs"

    def __str__(self) -> str:
        return str(self.value)
