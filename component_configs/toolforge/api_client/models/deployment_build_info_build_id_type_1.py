from enum import StrEnum


class DeploymentBuildInfoBuildIdType1(StrEnum):
    NO_BUILD_NEEDED = "no-build-needed"
    NO_ID_YET = "no-id-yet"

    def __str__(self) -> str:
        return str(self.value)
