from enum import StrEnum


class JobsNewContinuousJobPortProtocol(StrEnum):
    TCP = "tcp"
    UDP = "udp"

    def __str__(self) -> str:
        return str(self.value)
