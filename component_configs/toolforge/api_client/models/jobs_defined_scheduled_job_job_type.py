from enum import StrEnum


class JobsDefinedScheduledJobJobType(StrEnum):
    SCHEDULED = "scheduled"

    def __str__(self) -> str:
        return str(self.value)
