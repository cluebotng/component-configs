from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_email_option import JobsEmailOption
from ..models.jobs_storage_options_mount import JobsStorageOptionsMount
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jobs_common_job_status import JobsCommonJobStatus
    from ..models.jobs_scheduled_job_status import JobsScheduledJobStatus


T = TypeVar("T", bound="JobsDefinedCommonOptions")


@_attrs_define
class JobsDefinedCommonOptions:
    """
    Attributes:
        name (str): Unique name that identifies the job. Example: my-job.
        imagename (str): Container image the job uses. Example: tool-my-tool/tool-my-tool:latest.
        mount (JobsStorageOptionsMount | Unset): NFS mount configuration for the job. Default:
            JobsStorageOptionsMount.ALL. Example: none.
        memory (None | str | Unset): Job memory resource limit. Example: 1G.
        cpu (None | str | Unset): Job CPU resource limit. Example: 1.
        emails (JobsEmailOption | Unset): job emails setting. Example: all.
        image (str | Unset): Container image the job uses. Example: tool-my-tool/tool-my-tool:latest.
        image_state (str | Unset): Information about the image state, i.e, if it is stable, deprecated, or something
            else. Example: stable.
        status_short (str | Unset): Job status, short text. Example: Running..
        status_long (str | Unset): Job status, extended text. Example: Running since 30 seconds ago..
        status (JobsCommonJobStatus | JobsScheduledJobStatus | Unset): v2 of status_long|status_short, for standardized
            job status reporting
    """

    name: str
    imagename: str
    mount: JobsStorageOptionsMount | Unset = JobsStorageOptionsMount.ALL
    memory: None | str | Unset = UNSET
    cpu: None | str | Unset = UNSET
    emails: JobsEmailOption | Unset = UNSET
    image: str | Unset = UNSET
    image_state: str | Unset = UNSET
    status_short: str | Unset = UNSET
    status_long: str | Unset = UNSET
    status: JobsCommonJobStatus | JobsScheduledJobStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.jobs_common_job_status import JobsCommonJobStatus

        name = self.name

        imagename = self.imagename

        mount: str | Unset = UNSET
        if not isinstance(self.mount, Unset):
            mount = self.mount.value

        memory: None | str | Unset
        if isinstance(self.memory, Unset):
            memory = UNSET
        else:
            memory = self.memory

        cpu: None | str | Unset
        if isinstance(self.cpu, Unset):
            cpu = UNSET
        else:
            cpu = self.cpu

        emails: str | Unset = UNSET
        if not isinstance(self.emails, Unset):
            emails = self.emails.value

        image = self.image

        image_state = self.image_state

        status_short = self.status_short

        status_long = self.status_long

        status: dict[str, Any] | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, JobsCommonJobStatus):
            status = self.status.to_dict()
        else:
            status = self.status.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "imagename": imagename,
            }
        )
        if mount is not UNSET:
            field_dict["mount"] = mount
        if memory is not UNSET:
            field_dict["memory"] = memory
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if emails is not UNSET:
            field_dict["emails"] = emails
        if image is not UNSET:
            field_dict["image"] = image
        if image_state is not UNSET:
            field_dict["image_state"] = image_state
        if status_short is not UNSET:
            field_dict["status_short"] = status_short
        if status_long is not UNSET:
            field_dict["status_long"] = status_long
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.jobs_common_job_status import JobsCommonJobStatus
        from ..models.jobs_scheduled_job_status import JobsScheduledJobStatus

        d = dict(src_dict)
        name = d.pop("name")

        imagename = d.pop("imagename")

        _mount = d.pop("mount", UNSET)
        mount: JobsStorageOptionsMount | Unset
        if isinstance(_mount, Unset):
            mount = UNSET
        else:
            mount = JobsStorageOptionsMount(_mount)

        def _parse_memory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        memory = _parse_memory(d.pop("memory", UNSET))

        def _parse_cpu(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cpu = _parse_cpu(d.pop("cpu", UNSET))

        _emails = d.pop("emails", UNSET)
        emails: JobsEmailOption | Unset
        if isinstance(_emails, Unset):
            emails = UNSET
        else:
            emails = JobsEmailOption(_emails)

        image = d.pop("image", UNSET)

        image_state = d.pop("image_state", UNSET)

        status_short = d.pop("status_short", UNSET)

        status_long = d.pop("status_long", UNSET)

        def _parse_status(data: object) -> JobsCommonJobStatus | JobsScheduledJobStatus | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                status_type_0 = JobsCommonJobStatus.from_dict(data)

                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            status_type_2 = JobsScheduledJobStatus.from_dict(data)

            return status_type_2

        status = _parse_status(d.pop("status", UNSET))

        jobs_defined_common_options = cls(
            name=name,
            imagename=imagename,
            mount=mount,
            memory=memory,
            cpu=cpu,
            emails=emails,
            image=image,
            image_state=image_state,
            status_short=status_short,
            status_long=status_long,
            status=status,
        )

        jobs_defined_common_options.additional_properties = d
        return jobs_defined_common_options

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
