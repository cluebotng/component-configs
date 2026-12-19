from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.builds_build_parameters_envvars import BuildsBuildParametersEnvvars


T = TypeVar("T", bound="BuildsBuildParameters")


@_attrs_define
class BuildsBuildParameters:
    """
    Attributes:
        source_url (str): URL to the public git repository that contains the source code
            to build
        envvars (BuildsBuildParametersEnvvars | Unset): Environment variables and values to be set at build time
        image_name (str | Unset): The name of the image to be built
        ref (str | Unset): Source code reference to build (ex. a git branch name)
        use_deprecated_versions (bool | Unset): <- If set, it will use a deprecated version of the builder+runner
            images, use only as last resort while migrating. It will be ignored if `use_latest_versions` is `true`. Default:
            False.
        use_latest_versions (bool | Unset): <- If set, it will use the latest available versions of the builder+runner
            images, recommended if you want to be able to have some buffer before the old versions are removed Default:
            False.
    """

    source_url: str
    envvars: BuildsBuildParametersEnvvars | Unset = UNSET
    image_name: str | Unset = UNSET
    ref: str | Unset = UNSET
    use_deprecated_versions: bool | Unset = False
    use_latest_versions: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_url = self.source_url

        envvars: dict[str, Any] | Unset = UNSET
        if not isinstance(self.envvars, Unset):
            envvars = self.envvars.to_dict()

        image_name = self.image_name

        ref = self.ref

        use_deprecated_versions = self.use_deprecated_versions

        use_latest_versions = self.use_latest_versions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source_url": source_url,
            }
        )
        if envvars is not UNSET:
            field_dict["envvars"] = envvars
        if image_name is not UNSET:
            field_dict["image_name"] = image_name
        if ref is not UNSET:
            field_dict["ref"] = ref
        if use_deprecated_versions is not UNSET:
            field_dict["use_deprecated_versions"] = use_deprecated_versions
        if use_latest_versions is not UNSET:
            field_dict["use_latest_versions"] = use_latest_versions

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.builds_build_parameters_envvars import BuildsBuildParametersEnvvars

        d = dict(src_dict)
        source_url = d.pop("source_url")

        _envvars = d.pop("envvars", UNSET)
        envvars: BuildsBuildParametersEnvvars | Unset
        if isinstance(_envvars, Unset):
            envvars = UNSET
        else:
            envvars = BuildsBuildParametersEnvvars.from_dict(_envvars)

        image_name = d.pop("image_name", UNSET)

        ref = d.pop("ref", UNSET)

        use_deprecated_versions = d.pop("use_deprecated_versions", UNSET)

        use_latest_versions = d.pop("use_latest_versions", UNSET)

        builds_build_parameters = cls(
            source_url=source_url,
            envvars=envvars,
            image_name=image_name,
            ref=ref,
            use_deprecated_versions=use_deprecated_versions,
            use_latest_versions=use_latest_versions,
        )

        builds_build_parameters.additional_properties = d
        return builds_build_parameters

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
