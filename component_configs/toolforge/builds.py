import json
import re
from typing import Any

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
    def list(self) -> list[dict[str, Any]]:
        ret = self.tool.toolforge("build", "list", format="json", hide="stdout")
        return json.loads(ret.stdout).get("builds", [])

    def logs(self, build_id: str) -> str:
        return self.tool.toolforge("build", "logs", build_id, hide="both").stdout

    def failed_due_to_quota(self, build_id: str) -> bool:
        return QUOTA_FAILURE_RE.search(self.logs(build_id)) is not None

    def delete(self, build_id: str) -> None:
        self.tool.toolforge("build", "delete", "-y", build_id, hide="stdout")

    def clean_images(self) -> None:
        self.tool.toolforge("build", "clean", "-y", hide="stdout")

    def purge(self) -> None:
        self.tool.log("Removing all builds")
        for build in self.list():
            self.delete(build["build_id"])

        self.tool.log("Removing all images")
        self.clean_images()
