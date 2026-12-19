from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.builds_quota_category_item import BuildsQuotaCategoryItem


T = TypeVar("T", bound="BuildsQuotaCategory")


@_attrs_define
class BuildsQuotaCategory:
    """
    Attributes:
        items (list[BuildsQuotaCategoryItem] | Unset):
        name (str | Unset):
    """

    items: list[BuildsQuotaCategoryItem] | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.builds_quota_category_item import BuildsQuotaCategoryItem

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[BuildsQuotaCategoryItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = BuildsQuotaCategoryItem.from_dict(items_item_data)

                items.append(items_item)

        name = d.pop("name", UNSET)

        builds_quota_category = cls(
            items=items,
            name=name,
        )

        builds_quota_category.additional_properties = d
        return builds_quota_category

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
