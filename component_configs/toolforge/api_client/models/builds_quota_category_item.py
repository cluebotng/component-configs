from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuildsQuotaCategoryItem")


@_attrs_define
class BuildsQuotaCategoryItem:
    """
    Attributes:
        available (str | Unset):
        capacity (str | Unset):
        limit (str | Unset):
        name (str | Unset):
        used (str | Unset):
    """

    available: str | Unset = UNSET
    capacity: str | Unset = UNSET
    limit: str | Unset = UNSET
    name: str | Unset = UNSET
    used: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        capacity = self.capacity

        limit = self.limit

        name = self.name

        used = self.used

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available is not UNSET:
            field_dict["available"] = available
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if limit is not UNSET:
            field_dict["limit"] = limit
        if name is not UNSET:
            field_dict["name"] = name
        if used is not UNSET:
            field_dict["used"] = used

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        available = d.pop("available", UNSET)

        capacity = d.pop("capacity", UNSET)

        limit = d.pop("limit", UNSET)

        name = d.pop("name", UNSET)

        used = d.pop("used", UNSET)

        builds_quota_category_item = cls(
            available=available,
            capacity=capacity,
            limit=limit,
            name=name,
            used=used,
        )

        builds_quota_category_item.additional_properties = d
        return builds_quota_category_item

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
