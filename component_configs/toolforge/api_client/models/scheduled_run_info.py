from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.jobs_email_option import JobsEmailOption
from ..models.mount import Mount
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScheduledRunInfo")


@_attrs_define
class ScheduledRunInfo:
    """
    Attributes:
        command (str): Command to use to run this component, `launcher` will be prepended to it to load the environment
            if needed.
        schedule (str): If the job is a cronjob, execution schedule.
        cpu (str | Unset): Job CPU resource limit.
        emails (JobsEmailOption | Unset):
        memory (str | Unset): Job memory resource limit.
        mount (Mount | Unset):
        filelog (bool | Unset): Whether this job uses filelog or not.
        filelog_stderr (str | Unset): Path to the stderr file log.
        filelog_stdout (str | Unset): Path to the stdout file log.
        retry (int | Unset): Job retry policy. Zero means don't retry at all (the default)
        timeout (int | Unset): Maximum amount of seconds the job will be allowed to run before it is failed
    """

    command: str
    schedule: str
    cpu: str | Unset = UNSET
    emails: JobsEmailOption | Unset = UNSET
    memory: str | Unset = UNSET
    mount: Mount | Unset = UNSET
    filelog: bool | Unset = UNSET
    filelog_stderr: str | Unset = UNSET
    filelog_stdout: str | Unset = UNSET
    retry: int | Unset = UNSET
    timeout: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        command = self.command

        schedule = self.schedule

        cpu = self.cpu

        emails: str | Unset = UNSET
        if not isinstance(self.emails, Unset):
            emails = self.emails.value

        memory = self.memory

        mount: str | Unset = UNSET
        if not isinstance(self.mount, Unset):
            mount = self.mount.value

        filelog = self.filelog

        filelog_stderr = self.filelog_stderr

        filelog_stdout = self.filelog_stdout

        retry = self.retry

        timeout = self.timeout

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "command": command,
                "schedule": schedule,
            }
        )
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if emails is not UNSET:
            field_dict["emails"] = emails
        if memory is not UNSET:
            field_dict["memory"] = memory
        if mount is not UNSET:
            field_dict["mount"] = mount
        if filelog is not UNSET:
            field_dict["filelog"] = filelog
        if filelog_stderr is not UNSET:
            field_dict["filelog_stderr"] = filelog_stderr
        if filelog_stdout is not UNSET:
            field_dict["filelog_stdout"] = filelog_stdout
        if retry is not UNSET:
            field_dict["retry"] = retry
        if timeout is not UNSET:
            field_dict["timeout"] = timeout

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        command = d.pop("command")

        schedule = d.pop("schedule")

        cpu = d.pop("cpu", UNSET)

        _emails = d.pop("emails", UNSET)
        emails: JobsEmailOption | Unset
        if isinstance(_emails, Unset):
            emails = UNSET
        else:
            emails = JobsEmailOption(_emails)

        memory = d.pop("memory", UNSET)

        _mount = d.pop("mount", UNSET)
        mount: Mount | Unset
        if isinstance(_mount, Unset):
            mount = UNSET
        else:
            mount = Mount(_mount)

        filelog = d.pop("filelog", UNSET)

        filelog_stderr = d.pop("filelog_stderr", UNSET)

        filelog_stdout = d.pop("filelog_stdout", UNSET)

        retry = d.pop("retry", UNSET)

        timeout = d.pop("timeout", UNSET)

        scheduled_run_info = cls(
            command=command,
            schedule=schedule,
            cpu=cpu,
            emails=emails,
            memory=memory,
            mount=mount,
            filelog=filelog,
            filelog_stderr=filelog_stderr,
            filelog_stdout=filelog_stdout,
            retry=retry,
            timeout=timeout,
        )

        return scheduled_run_info
