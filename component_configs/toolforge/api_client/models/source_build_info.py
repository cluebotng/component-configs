from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_build_info_envvars import SourceBuildInfoEnvvars


T = TypeVar("T", bound="SourceBuildInfo")


@_attrs_define
class SourceBuildInfo:
    """
    Attributes:
        repository (str): URL of the public git repository with the code to build.
        ref (str): Git ref to build from. This can be a tag, a branch name or a commit SHA.
        use_latest_versions (bool | Unset): If set, it will use the latest buildpacks and run images for this build.
            Helpful to always get the latest versions or test them before they become standard.
        use_deprecated_versions (bool | Unset): If set, it will use the deprecated buildpacks and run images for this
            build. Helpful while migrating to the newer buildpacks.
        envvars (SourceBuildInfoEnvvars | Unset): Environment variables and values to be set at build time
    """

    repository: str
    ref: str
    use_latest_versions: bool | Unset = UNSET
    use_deprecated_versions: bool | Unset = UNSET
    envvars: SourceBuildInfoEnvvars | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        repository = self.repository

        ref = self.ref

        use_latest_versions = self.use_latest_versions

        use_deprecated_versions = self.use_deprecated_versions

        envvars: dict[str, Any] | Unset = UNSET
        if not isinstance(self.envvars, Unset):
            envvars = self.envvars.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "repository": repository,
                "ref": ref,
            }
        )
        if use_latest_versions is not UNSET:
            field_dict["use_latest_versions"] = use_latest_versions
        if use_deprecated_versions is not UNSET:
            field_dict["use_deprecated_versions"] = use_deprecated_versions
        if envvars is not UNSET:
            field_dict["envvars"] = envvars

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.source_build_info_envvars import SourceBuildInfoEnvvars

        d = dict(src_dict)
        repository = d.pop("repository")

        ref = d.pop("ref")

        use_latest_versions = d.pop("use_latest_versions", UNSET)

        use_deprecated_versions = d.pop("use_deprecated_versions", UNSET)

        _envvars = d.pop("envvars", UNSET)
        envvars: SourceBuildInfoEnvvars | Unset
        if isinstance(_envvars, Unset):
            envvars = UNSET
        else:
            envvars = SourceBuildInfoEnvvars.from_dict(_envvars)

        source_build_info = cls(
            repository=repository,
            ref=ref,
            use_latest_versions=use_latest_versions,
            use_deprecated_versions=use_deprecated_versions,
            envvars=envvars,
        )

        return source_build_info
