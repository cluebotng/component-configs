from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SourceBuildReference")


@_attrs_define
class SourceBuildReference:
    """
    Attributes:
        reuse_from (str): Component to re-use the build from.
    """

    reuse_from: str

    def to_dict(self) -> dict[str, Any]:
        reuse_from = self.reuse_from

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reuse_from": reuse_from,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reuse_from = d.pop("reuse_from")

        source_build_reference = cls(
            reuse_from=reuse_from,
        )

        return source_build_reference
