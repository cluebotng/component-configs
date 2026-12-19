from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.jobs_email_option import JobsEmailOption
from ..models.jobs_new_scheduled_job_job_type import JobsNewScheduledJobJobType
from ..models.jobs_storage_options_mount import JobsStorageOptionsMount
from ..types import UNSET, Unset

T = TypeVar("T", bound="JobsNewScheduledJob")


@_attrs_define
class JobsNewScheduledJob:
    """
    Attributes:
        name (str): Unique name that identifies the job. Example: my-job.
        imagename (str): Container image the job uses. Example: tool-my-tool/tool-my-tool:latest.
        cmd (str): Command that this job is executing. Example: ./some-command.sh --with-args.
        schedule (str): If the job is a cronjob, execution schedule. Example: @hourly.
        mount (JobsStorageOptionsMount | Unset): NFS mount configuration for the job. Default:
            JobsStorageOptionsMount.ALL. Example: none.
        memory (None | str | Unset): Job memory resource limit. Example: 1G.
        cpu (None | str | Unset): Job CPU resource limit. Example: 1.
        emails (JobsEmailOption | Unset): job emails setting. Example: all.
        filelog (bool | Unset): Whether this job uses filelog or not. Default: False. Example: False.
        filelog_stdout (None | str | Unset): Path to the stdout file log. Example: logs/my-job.out.
        filelog_stderr (None | str | Unset): Path to the stderr file log. Example: logs/my-job.err.
        job_type (JobsNewScheduledJobJobType | Unset):
        retry (int | Unset): Job retry policy. Zero means don't retry at all (the default) Default: 0. Example: 0.
        timeout (int | None | Unset): Maximum amount of seconds the job will be allowed to run before it is failed
            Example: 120.
    """

    name: str
    imagename: str
    cmd: str
    schedule: str
    mount: JobsStorageOptionsMount | Unset = JobsStorageOptionsMount.ALL
    memory: None | str | Unset = UNSET
    cpu: None | str | Unset = UNSET
    emails: JobsEmailOption | Unset = UNSET
    filelog: bool | Unset = False
    filelog_stdout: None | str | Unset = UNSET
    filelog_stderr: None | str | Unset = UNSET
    job_type: JobsNewScheduledJobJobType | Unset = UNSET
    retry: int | Unset = 0
    timeout: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        imagename = self.imagename

        cmd = self.cmd

        schedule = self.schedule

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

        job_type: str | Unset = UNSET
        if not isinstance(self.job_type, Unset):
            job_type = self.job_type.value

        retry = self.retry

        timeout: int | None | Unset
        if isinstance(self.timeout, Unset):
            timeout = UNSET
        else:
            timeout = self.timeout

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "imagename": imagename,
                "cmd": cmd,
                "schedule": schedule,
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
        if filelog is not UNSET:
            field_dict["filelog"] = filelog
        if filelog_stdout is not UNSET:
            field_dict["filelog_stdout"] = filelog_stdout
        if filelog_stderr is not UNSET:
            field_dict["filelog_stderr"] = filelog_stderr
        if job_type is not UNSET:
            field_dict["job_type"] = job_type
        if retry is not UNSET:
            field_dict["retry"] = retry
        if timeout is not UNSET:
            field_dict["timeout"] = timeout

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        imagename = d.pop("imagename")

        cmd = d.pop("cmd")

        schedule = d.pop("schedule")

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

        _job_type = d.pop("job_type", UNSET)
        job_type: JobsNewScheduledJobJobType | Unset
        if isinstance(_job_type, Unset):
            job_type = UNSET
        else:
            job_type = JobsNewScheduledJobJobType(_job_type)

        retry = d.pop("retry", UNSET)

        def _parse_timeout(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timeout = _parse_timeout(d.pop("timeout", UNSET))

        jobs_new_scheduled_job = cls(
            name=name,
            imagename=imagename,
            cmd=cmd,
            schedule=schedule,
            mount=mount,
            memory=memory,
            cpu=cpu,
            emails=emails,
            filelog=filelog,
            filelog_stdout=filelog_stdout,
            filelog_stderr=filelog_stderr,
            job_type=job_type,
            retry=retry,
            timeout=timeout,
        )

        jobs_new_scheduled_job.additional_properties = d
        return jobs_new_scheduled_job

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
