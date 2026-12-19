from enum import StrEnum


class ToolConfigConfigVersionType0(StrEnum):
    V1 = "v1"
    V1BETA1 = "v1beta1"

    def __str__(self) -> str:
        return str(self.value)
