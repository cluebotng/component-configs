import io
import json

from component_configs.toolforge.base import ToolforgeComponent


class Envvars(ToolforgeComponent):
    def list(self) -> dict[str, str]:
        ret = self.tool.toolforge("envvars", "list", format="json", hide="stdout")
        return {envvar["name"]: envvar["value"] for envvar in json.loads(ret.stdout).get("envvars", [])}

    def get(self, names: list[str]) -> dict[str, str] | None:
        if not names:
            return {}

        envvars = self.list()
        missing = [name for name in names if name not in envvars]
        for name in missing:
            self.tool.log(f"Failed to find variable {name}")

        if missing:
            return None
        return {name: envvars[name] for name in names}

    def create(self, name: str, value: str) -> None:
        self.tool.toolforge("envvars", "create", name, hide="both", in_stream=io.StringIO(value))
