from enum import StrEnum


class JobsEmailOption(StrEnum):
    ALL = "all"
    NONE = "none"
    ONFAILURE = "onfailure"
    ONFINISH = "onfinish"

    def __str__(self) -> str:
        return str(self.value)
