import json
import re

from component_configs.toolforge.api import ApiError, describe_response, unwrap
from component_configs.toolforge.api_client.api.builds import builds_clean, builds_delete, builds_list, builds_logs
from component_configs.toolforge.api_client.models import (
    BuildsBuild,
    BuildsCleanResponse,
    BuildsDeleteResponse,
    BuildsListResponse,
)
from component_configs.toolforge.base import ToolforgeComponent

QUOTA_FAILURE_RE = re.compile(
    r"^\[step-export] [0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]+Z "
    r"ERROR: failed to export: "
    r"failed to write image to the following tags: \[(?P<image>\S+): .*?DENIED: "
    r"adding (?P<requested>[0-9.]+ \S+) of storage resource, "
    r"which when updated to current usage of (?P<usage>[0-9.]+ \S+) "
    r"will exceed the configured upper limit of (?P<limit>[0-9.]+ \S+)\.",
    re.MULTILINE,
)


class Builds(ToolforgeComponent):
    def list(self) -> list[BuildsBuild]:
        return unwrap(builds_list.sync_detailed(self.tool.name, client=self.tool.api), BuildsListResponse).builds or []

    def logs(self, build_id: str) -> str:
        response = self.tool.api.get_httpx_client().request(**builds_logs._get_kwargs(self.tool.name, build_id))
        if response.status_code != 200:
            raise ApiError(describe_response(response))
        return "\n".join(json.loads(line).get("line", "") for line in response.text.splitlines() if line)

    def failed_due_to_quota(self, build_id: str) -> bool:
        return QUOTA_FAILURE_RE.search(self.logs(build_id)) is not None

    def delete(self, build_id: str) -> None:
        unwrap(builds_delete.sync_detailed(self.tool.name, build_id, client=self.tool.api), BuildsDeleteResponse)

    def clean_images(self) -> None:
        unwrap(builds_clean.sync_detailed(self.tool.name, client=self.tool.api), BuildsCleanResponse)

    def purge(self) -> None:
        self.tool.log("Removing all builds")
        for build in self.list():
            self.delete(build.build_id)

        self.tool.log("Removing all images")
        self.clean_images()
