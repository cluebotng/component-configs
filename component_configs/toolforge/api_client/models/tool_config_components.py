from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.continuous_component_info import ContinuousComponentInfo
    from ..models.scheduled_component_info import ScheduledComponentInfo
    from ..models.web_service_component_info import WebServiceComponentInfo


T = TypeVar("T", bound="ToolConfigComponents")


@_attrs_define
class ToolConfigComponents:
    """List of components to run. Each component matches a continuous job, scheduled job, one-off job or webservice."""

    additional_properties: dict[str, ContinuousComponentInfo | ScheduledComponentInfo | WebServiceComponentInfo] = (
        _attrs_field(init=False, factory=dict)
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.continuous_component_info import ContinuousComponentInfo
        from ..models.scheduled_component_info import ScheduledComponentInfo

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(prop, ContinuousComponentInfo) or isinstance(prop, ScheduledComponentInfo):
                field_dict[prop_name] = prop.to_dict()
            else:
                field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.continuous_component_info import ContinuousComponentInfo
        from ..models.scheduled_component_info import ScheduledComponentInfo
        from ..models.web_service_component_info import WebServiceComponentInfo

        d = dict(src_dict)
        tool_config_components = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(
                data: object,
            ) -> ContinuousComponentInfo | ScheduledComponentInfo | WebServiceComponentInfo:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemascomponents_component_info_type_0 = ContinuousComponentInfo.from_dict(data)

                    return componentsschemascomponents_component_info_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemascomponents_component_info_type_1 = ScheduledComponentInfo.from_dict(data)

                    return componentsschemascomponents_component_info_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemascomponents_component_info_type_2 = WebServiceComponentInfo.from_dict(data)

                return componentsschemascomponents_component_info_type_2

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        tool_config_components.additional_properties = additional_properties
        return tool_config_components

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ContinuousComponentInfo | ScheduledComponentInfo | WebServiceComponentInfo:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: ContinuousComponentInfo | ScheduledComponentInfo | WebServiceComponentInfo
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
