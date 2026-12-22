from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.prebuilt_build_info import PrebuiltBuildInfo
    from ..models.source_build_info import SourceBuildInfo
    from ..models.source_build_reference import SourceBuildReference
    from ..models.web_service_run_info import WebServiceRunInfo


T = TypeVar("T", bound="WebServiceComponentInfo")


@_attrs_define
class WebServiceComponentInfo:
    """
    Attributes:
        build (PrebuiltBuildInfo | SourceBuildInfo | SourceBuildReference):
        component_type (Literal['webservice']):
        run (WebServiceRunInfo | Unset):
    """

    build: PrebuiltBuildInfo | SourceBuildInfo | SourceBuildReference
    component_type: Literal["webservice"]
    run: WebServiceRunInfo | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.source_build_info import SourceBuildInfo
        from ..models.source_build_reference import SourceBuildReference

        build: dict[str, Any]
        if isinstance(self.build, SourceBuildInfo) or isinstance(self.build, SourceBuildReference):
            build = self.build.to_dict()
        else:
            build = self.build.to_dict()

        component_type = self.component_type

        run: dict[str, Any] | Unset = UNSET
        if not isinstance(self.run, Unset):
            run = self.run.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "build": build,
                "component_type": component_type,
            }
        )
        if run is not UNSET:
            field_dict["run"] = run

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.prebuilt_build_info import PrebuiltBuildInfo
        from ..models.source_build_info import SourceBuildInfo
        from ..models.source_build_reference import SourceBuildReference
        from ..models.web_service_run_info import WebServiceRunInfo

        d = dict(src_dict)

        def _parse_build(data: object) -> PrebuiltBuildInfo | SourceBuildInfo | SourceBuildReference:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                build_type_0 = SourceBuildInfo.from_dict(data)

                return build_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                build_type_1 = SourceBuildReference.from_dict(data)

                return build_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            build_type_2 = PrebuiltBuildInfo.from_dict(data)

            return build_type_2

        build = _parse_build(d.pop("build"))

        component_type = cast(Literal["webservice"], d.pop("component_type"))
        if component_type != "webservice":
            raise ValueError(f"component_type must match const 'webservice', got '{component_type}'")

        _run = d.pop("run", UNSET)
        run: WebServiceRunInfo | Unset
        if isinstance(_run, Unset):
            run = UNSET
        else:
            run = WebServiceRunInfo.from_dict(_run)

        web_service_component_info = cls(
            build=build,
            component_type=component_type,
            run=run,
        )

        return web_service_component_info
