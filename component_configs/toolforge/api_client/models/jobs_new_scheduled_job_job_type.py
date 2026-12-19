from enum import StrEnum


class JobsNewScheduledJobJobType(StrEnum):
    SCHEDULED = "scheduled"

    def __str__(self) -> str:
        return str(self.value)
