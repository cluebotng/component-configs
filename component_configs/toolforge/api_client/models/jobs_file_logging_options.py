from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_storage_options_mount import JobsStorageOptionsMount
from ..types import UNSET, Unset

T = TypeVar("T", bound="JobsFileLoggingOptions")


@_attrs_define
class JobsFileLoggingOptions:
    """
    Attributes:
        mount (JobsStorageOptionsMount | Unset): NFS mount configuration for the job. Default:
            JobsStorageOptionsMount.ALL. Example: none.
        filelog (bool | Unset): Whether this job uses filelog or not. Default: False. Example: False.
        filelog_stdout (None | str | Unset): Path to the stdout file log. Example: logs/my-job.out.
        filelog_stderr (None | str | Unset): Path to the stderr file log. Example: logs/my-job.err.
    """

    mount: JobsStorageOptionsMount | Unset = JobsStorageOptionsMount.ALL
    filelog: bool | Unset = False
    filelog_stdout: None | str | Unset = UNSET
    filelog_stderr: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mount: str | Unset = UNSET
        if not isinstance(self.mount, Unset):
            mount = self.mount.value

        filelog = self.filelog

        filelog_stdout: None | str | Unset
        if isinstance(self.filelog_stdout, Unset):
            filelog_stdout = UNSET
        else:
            filelog_stdout = self.filelog_stdout

        filelog_stderr: None | str | Unset
        if isinstance(self.filelog_stderr, Unset):
            filelog_stderr = UNSET
        else:
            filelog_stderr = self.filelog_stderr

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mount is not UNSET:
            field_dict["mount"] = mount
        if filelog is not UNSET:
            field_dict["filelog"] = filelog
        if filelog_stdout is not UNSET:
            field_dict["filelog_stdout"] = filelog_stdout
        if filelog_stderr is not UNSET:
            field_dict["filelog_stderr"] = filelog_stderr

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _mount = d.pop("mount", UNSET)
        mount: JobsStorageOptionsMount | Unset
        if isinstance(_mount, Unset):
            mount = UNSET
        else:
            mount = JobsStorageOptionsMount(_mount)

        filelog = d.pop("filelog", UNSET)

        def _parse_filelog_stdout(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filelog_stdout = _parse_filelog_stdout(d.pop("filelog_stdout", UNSET))

        def _parse_filelog_stderr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filelog_stderr = _parse_filelog_stderr(d.pop("filelog_stderr", UNSET))

        jobs_file_logging_options = cls(
            mount=mount,
            filelog=filelog,
            filelog_stdout=filelog_stdout,
            filelog_stderr=filelog_stderr,
        )

        jobs_file_logging_options.additional_properties = d
        return jobs_file_logging_options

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
