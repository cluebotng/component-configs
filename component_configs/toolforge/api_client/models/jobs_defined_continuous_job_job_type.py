from enum import StrEnum


class JobsDefinedContinuousJobJobType(StrEnum):
    CONTINUOUS = "continuous"

    def __str__(self) -> str:
        return str(self.value)
