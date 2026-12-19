from enum import StrEnum


class JobsNewContinuousJobJobType(StrEnum):
    CONTINUOUS = "continuous"

    def __str__(self) -> str:
        return str(self.value)
