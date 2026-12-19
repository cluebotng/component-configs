from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.jobs_email_option import JobsEmailOption
from ..models.mount import Mount
from ..models.port_protocol import PortProtocol
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContinuousRunInfo")


@_attrs_define
class ContinuousRunInfo:
    """
    Attributes:
        command (str): Command to use to run this component, `launcher` will be prepended to it to load the environment
            if needed.
        cpu (str | Unset): Job CPU resource limit.
        emails (JobsEmailOption | Unset):
        memory (str | Unset): Job memory resource limit.
        mount (Mount | Unset):
        filelog (bool | Unset): Whether this job uses filelog or not.
        filelog_stderr (str | Unset): Path to the stderr file log.
        filelog_stdout (str | Unset): Path to the stdout file log.
        port (int | Unset): Port where the service listens on. Other components can then address this one with
            `http://<this_component_name>:<port>`
        port_protocol (PortProtocol | Unset):
        publish (str | Unset): If set, it will expose this component to the internet via
            https://<tool_name>.toolforge.org<path>. Only the root path '/' is supported for now.
        replicas (int | Unset): Number of replicas to be used for the job. Configurable only when continuous is true.
        health_check_script (str | Unset): Script/command to run to check that the service is running correctly. This
            will run inside the same container as the service itself.
        health_check_http (str | Unset): HTTP path to query for the status of the system. It expects an HTTP 200 OK
            response, anything else is interpreted as failure.
    """

    command: str
    cpu: str | Unset = UNSET
    emails: JobsEmailOption | Unset = UNSET
    memory: str | Unset = UNSET
    mount: Mount | Unset = UNSET
    filelog: bool | Unset = UNSET
    filelog_stderr: str | Unset = UNSET
    filelog_stdout: str | Unset = UNSET
    port: int | Unset = UNSET
    port_protocol: PortProtocol | Unset = UNSET
    publish: str | Unset = UNSET
    replicas: int | Unset = UNSET
    health_check_script: str | Unset = UNSET
    health_check_http: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        command = self.command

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

        port = self.port

        port_protocol: str | Unset = UNSET
        if not isinstance(self.port_protocol, Unset):
            port_protocol = self.port_protocol.value

        publish = self.publish

        replicas = self.replicas

        health_check_script = self.health_check_script

        health_check_http = self.health_check_http

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "command": command,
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
        if port is not UNSET:
            field_dict["port"] = port
        if port_protocol is not UNSET:
            field_dict["port_protocol"] = port_protocol
        if publish is not UNSET:
            field_dict["publish"] = publish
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
        command = d.pop("command")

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

        port = d.pop("port", UNSET)

        _port_protocol = d.pop("port_protocol", UNSET)
        port_protocol: PortProtocol | Unset
        if isinstance(_port_protocol, Unset):
            port_protocol = UNSET
        else:
            port_protocol = PortProtocol(_port_protocol)

        publish = d.pop("publish", UNSET)

        replicas = d.pop("replicas", UNSET)

        health_check_script = d.pop("health_check_script", UNSET)

        health_check_http = d.pop("health_check_http", UNSET)

        continuous_run_info = cls(
            command=command,
            cpu=cpu,
            emails=emails,
            memory=memory,
            mount=mount,
            filelog=filelog,
            filelog_stderr=filelog_stderr,
            filelog_stdout=filelog_stdout,
            port=port,
            port_protocol=port_protocol,
            publish=publish,
            replicas=replicas,
            health_check_script=health_check_script,
            health_check_http=health_check_http,
        )

        return continuous_run_info
