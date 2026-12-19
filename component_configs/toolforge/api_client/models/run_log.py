from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RunLog")


@_attrs_define
class RunLog:
    """
    Attributes:
        job_name (str):
        datetime_ (datetime.datetime):
        message (str):
        source (Literal['run-logs'] | Unset):  Default: 'run-logs'.
        pod (str | Unset):  Default: ''.
        container (str | Unset):  Default: ''.
    """

    job_name: str
    datetime_: datetime.datetime
    message: str
    source: Literal["run-logs"] | Unset = "run-logs"
    pod: str | Unset = ""
    container: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_name = self.job_name

        datetime_ = self.datetime_.isoformat()

        message = self.message

        source = self.source

        pod = self.pod

        container = self.container

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "job_name": job_name,
                "datetime": datetime_,
                "message": message,
            }
        )
        if source is not UNSET:
            field_dict["source"] = source
        if pod is not UNSET:
            field_dict["pod"] = pod
        if container is not UNSET:
            field_dict["container"] = container

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        job_name = d.pop("job_name")

        datetime_ = datetime.datetime.fromisoformat(d.pop("datetime"))

        message = d.pop("message")

        source = cast(Literal["run-logs"] | Unset, d.pop("source", UNSET))
        if source != "run-logs" and not isinstance(source, Unset):
            raise ValueError(f"source must match const 'run-logs', got '{source}'")

        pod = d.pop("pod", UNSET)

        container = d.pop("container", UNSET)

        run_log = cls(
            job_name=job_name,
            datetime_=datetime_,
            message=message,
            source=source,
            pod=pod,
            container=container,
        )

        run_log.additional_properties = d
        return run_log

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
