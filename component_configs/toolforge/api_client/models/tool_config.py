from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.tool_config_config_version_type_0 import ToolConfigConfigVersionType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.config_defaults import ConfigDefaults
    from ..models.tool_config_components import ToolConfigComponents


T = TypeVar("T", bound="ToolConfig")


@_attrs_define
class ToolConfig:
    """
    Attributes:
        config_version (None | ToolConfigConfigVersionType0 | Unset):  Default: ToolConfigConfigVersionType0.V1.
        source_url (str | Unset): If passed, it will ignore anything else and try to fetch the configuration from the
            given URL on every deploy.
        defaults (ConfigDefaults | Unset):
        components (ToolConfigComponents | Unset): List of components to run. Each component matches a continuous job,
            scheduled job, one-off job or webservice.
    """

    config_version: None | ToolConfigConfigVersionType0 | Unset = ToolConfigConfigVersionType0.V1
    source_url: str | Unset = UNSET
    defaults: ConfigDefaults | Unset = UNSET
    components: ToolConfigComponents | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        config_version: None | str | Unset
        if isinstance(self.config_version, Unset):
            config_version = UNSET
        elif isinstance(self.config_version, ToolConfigConfigVersionType0):
            config_version = self.config_version.value
        else:
            config_version = self.config_version

        source_url = self.source_url

        defaults: dict[str, Any] | Unset = UNSET
        if not isinstance(self.defaults, Unset):
            defaults = self.defaults.to_dict()

        components: dict[str, Any] | Unset = UNSET
        if not isinstance(self.components, Unset):
            components = self.components.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config_version is not UNSET:
            field_dict["config_version"] = config_version
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
        if defaults is not UNSET:
            field_dict["defaults"] = defaults
        if components is not UNSET:
            field_dict["components"] = components

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.config_defaults import ConfigDefaults
        from ..models.tool_config_components import ToolConfigComponents

        d = dict(src_dict)

        def _parse_config_version(data: object) -> None | ToolConfigConfigVersionType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                config_version_type_0 = ToolConfigConfigVersionType0(data)

                return config_version_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ToolConfigConfigVersionType0 | Unset, data)

        config_version = _parse_config_version(d.pop("config_version", UNSET))

        source_url = d.pop("source_url", UNSET)

        _defaults = d.pop("defaults", UNSET)
        defaults: ConfigDefaults | Unset
        if isinstance(_defaults, Unset):
            defaults = UNSET
        else:
            defaults = ConfigDefaults.from_dict(_defaults)

        _components = d.pop("components", UNSET)
        components: ToolConfigComponents | Unset
        if isinstance(_components, Unset):
            components = UNSET
        else:
            components = ToolConfigComponents.from_dict(_components)

        tool_config = cls(
            config_version=config_version,
            source_url=source_url,
            defaults=defaults,
            components=components,
        )

        return tool_config
