from enum import StrEnum


class JobsNewWebserviceJobJobType(StrEnum):
    WEBSERVICE = "webservice"

    def __str__(self) -> str:
        return str(self.value)
