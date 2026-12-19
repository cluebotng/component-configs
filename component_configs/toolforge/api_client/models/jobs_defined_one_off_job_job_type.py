from enum import StrEnum


class JobsDefinedOneOffJobJobType(StrEnum):
    ONE_OFF = "one-off"

    def __str__(self) -> str:
        return str(self.value)
