from enum import StrEnum


class JobsDefinedWebserviceJobJobType(StrEnum):
    WEBSERVICE = "webservice"

    def __str__(self) -> str:
        return str(self.value)
