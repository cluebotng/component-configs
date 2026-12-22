from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PrebuiltBuildInfo")


@_attrs_define
class PrebuiltBuildInfo:
    """
    Attributes:
        use_prebuilt (str): Existing image to use instead of building one, for example a Toolforge image from `toolforge
            jobs images` or an image built by another tool.
    """

    use_prebuilt: str

    def to_dict(self) -> dict[str, Any]:
        use_prebuilt = self.use_prebuilt

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "use_prebuilt": use_prebuilt,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        use_prebuilt = d.pop("use_prebuilt")

        prebuilt_build_info = cls(
            use_prebuilt=use_prebuilt,
        )

        return prebuilt_build_info
