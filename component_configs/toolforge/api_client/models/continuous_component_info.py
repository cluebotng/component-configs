from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.continuous_run_info import ContinuousRunInfo
    from ..models.prebuilt_build_info import PrebuiltBuildInfo
    from ..models.source_build_info import SourceBuildInfo
    from ..models.source_build_reference import SourceBuildReference


T = TypeVar("T", bound="ContinuousComponentInfo")


@_attrs_define
class ContinuousComponentInfo:
    """
    Attributes:
        build (PrebuiltBuildInfo | SourceBuildInfo | SourceBuildReference):
        run (ContinuousRunInfo):
        component_type (Literal['continuous'] | Unset):  Default: 'continuous'.
    """

    build: PrebuiltBuildInfo | SourceBuildInfo | SourceBuildReference
    run: ContinuousRunInfo
    component_type: Literal["continuous"] | Unset = "continuous"

    def to_dict(self) -> dict[str, Any]:
        from ..models.source_build_info import SourceBuildInfo
        from ..models.source_build_reference import SourceBuildReference

        build: dict[str, Any]
        if isinstance(self.build, SourceBuildInfo) or isinstance(self.build, SourceBuildReference):
            build = self.build.to_dict()
        else:
            build = self.build.to_dict()

        run = self.run.to_dict()

        component_type = self.component_type

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "build": build,
                "run": run,
            }
        )
        if component_type is not UNSET:
            field_dict["component_type"] = component_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.continuous_run_info import ContinuousRunInfo
        from ..models.prebuilt_build_info import PrebuiltBuildInfo
        from ..models.source_build_info import SourceBuildInfo
        from ..models.source_build_reference import SourceBuildReference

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

        run = ContinuousRunInfo.from_dict(d.pop("run"))

        component_type = cast(Literal["continuous"] | Unset, d.pop("component_type", UNSET))
        if component_type != "continuous" and not isinstance(component_type, Unset):
            raise ValueError(f"component_type must match const 'continuous', got '{component_type}'")

        continuous_component_info = cls(
            build=build,
            run=run,
            component_type=component_type,
        )

        return continuous_component_info
