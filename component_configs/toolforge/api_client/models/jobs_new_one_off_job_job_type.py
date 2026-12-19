from enum import StrEnum


class JobsNewOneOffJobJobType(StrEnum):
    ONE_OFF = "one-off"

    def __str__(self) -> str:
        return str(self.value)
