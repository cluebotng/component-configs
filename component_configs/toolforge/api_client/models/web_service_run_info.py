from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.jobs_email_option import JobsEmailOption
from ..models.mount import Mount
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebServiceRunInfo")


@_attrs_define
class WebServiceRunInfo:
    """
    Attributes:
        cpu (str | Unset): Job CPU resource limit.
        emails (JobsEmailOption | Unset):
        memory (str | Unset): Job memory resource limit.
        mount (Mount | Unset):
        command (str | Unset): Command to use to run this component, `launcher` will be prepended to it to load the
            environment if needed. If not set, the `web` entry of the Procfile is used.
        port (int | Unset): Port the webservice should listen on. When not set, jobs-api resolves it from the image's
            webservice defaults.
        replicas (int | Unset): Number of replicas to be used for the job.
        health_check_script (str | Unset): Script/command to run to check that the service is running correctly. This
            will run inside the same container as the service itself.
        health_check_http (str | Unset): HTTP path to query for the status of the system. It expects an HTTP 200 OK
            response, anything else is interpreted as failure.
    """

    cpu: str | Unset = UNSET
    emails: JobsEmailOption | Unset = UNSET
    memory: str | Unset = UNSET
    mount: Mount | Unset = UNSET
    command: str | Unset = UNSET
    port: int | Unset = UNSET
    replicas: int | Unset = UNSET
    health_check_script: str | Unset = UNSET
    health_check_http: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cpu = self.cpu

        emails: str | Unset = UNSET
        if not isinstance(self.emails, Unset):
            emails = self.emails.value

        memory = self.memory

        mount: str | Unset = UNSET
        if not isinstance(self.mount, Unset):
            mount = self.mount.value

        command = self.command

        port = self.port

        replicas = self.replicas

        health_check_script = self.health_check_script

        health_check_http = self.health_check_http

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if emails is not UNSET:
            field_dict["emails"] = emails
        if memory is not UNSET:
            field_dict["memory"] = memory
        if mount is not UNSET:
            field_dict["mount"] = mount
        if command is not UNSET:
            field_dict["command"] = command
        if port is not UNSET:
            field_dict["port"] = port
        if replicas is not UNSET:
            field_dict["replicas"] = replicas
        if health_check_script is not UNSET:
            field_dict["health_check_script"] = health_check_script
        if health_check_http is not UNSET:
            field_dict["health_check_http"] = health_check_http

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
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

        command = d.pop("command", UNSET)

        port = d.pop("port", UNSET)

        replicas = d.pop("replicas", UNSET)

        health_check_script = d.pop("health_check_script", UNSET)

        health_check_http = d.pop("health_check_http", UNSET)

        web_service_run_info = cls(
            cpu=cpu,
            emails=emails,
            memory=memory,
            mount=mount,
            command=command,
            port=port,
            replicas=replicas,
            health_check_script=health_check_script,
            health_check_http=health_check_http,
        )

        return web_service_run_info
