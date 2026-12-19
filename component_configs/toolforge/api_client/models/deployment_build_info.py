from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deployment_build_info_build_id_type_1 import DeploymentBuildInfoBuildIdType1
from ..models.deployment_build_state import DeploymentBuildState
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentBuildInfo")


@_attrs_define
class DeploymentBuildInfo:
    """
    Attributes:
        build_id (DeploymentBuildInfoBuildIdType1 | str):
        build_status (DeploymentBuildState):
        build_image (str | Unset):  Default: 'no-image-yet'.
        build_long_status (str | Unset):  Default: ''.
    """

    build_id: DeploymentBuildInfoBuildIdType1 | str
    build_status: DeploymentBuildState
    build_image: str | Unset = "no-image-yet"
    build_long_status: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build_id: str
        if isinstance(self.build_id, DeploymentBuildInfoBuildIdType1):
            build_id = self.build_id.value
        else:
            build_id = self.build_id

        build_status = self.build_status.value

        build_image: str | Unset
        if isinstance(self.build_image, Unset):
            build_image = UNSET
        else:
            build_image = self.build_image

        build_long_status = self.build_long_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "build_id": build_id,
                "build_status": build_status,
            }
        )
        if build_image is not UNSET:
            field_dict["build_image"] = build_image
        if build_long_status is not UNSET:
            field_dict["build_long_status"] = build_long_status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_build_id(data: object) -> DeploymentBuildInfoBuildIdType1 | str:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                build_id_type_1 = DeploymentBuildInfoBuildIdType1(data)

                return build_id_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeploymentBuildInfoBuildIdType1 | str, data)

        build_id = _parse_build_id(d.pop("build_id"))

        build_status = DeploymentBuildState(d.pop("build_status"))

        def _parse_build_image(data: object) -> str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(str | Unset, data)

        build_image = _parse_build_image(d.pop("build_image", UNSET))

        build_long_status = d.pop("build_long_status", UNSET)

        deployment_build_info = cls(
            build_id=build_id,
            build_status=build_status,
            build_image=build_image,
            build_long_status=build_long_status,
        )

        deployment_build_info.additional_properties = d
        return deployment_build_info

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
