import dataclasses
import json
from typing import Any

from jinja2 import Environment, StrictUndefined

from component_configs.settings import REPO_DIR


@dataclasses.dataclass
class StaticFile:
    source: str | None
    target: str
    mode: str
    replace: dict[str, str]
    variables: list[str]
    remove: bool

    def load(self) -> str:
        if self.source is None:
            raise RuntimeError(f"static file must have source: {self}")

        source_dir = "templates" if self.source.endswith(".j2") else "files"
        path = REPO_DIR / "config" / "static-files" / source_dir / self.source
        with path.open("r") as fh:
            return fh.read()

    def render(self, data: dict[str, str]) -> str:
        template_variables = self.replace | {k: data[k] for k in self.variables}

        content = self.load()
        if template_variables:
            env = Environment(undefined=StrictUndefined)
            env.filters["fromjson"] = json.loads
            template = env.from_string(content)
            return template.render(**template_variables)
        return content

    @staticmethod
    def from_values(data: dict[str, Any]) -> "StaticFile":
        return StaticFile(
            source=data.get("source"),
            target=data["target"],
            mode=data.get("mode", "0600"),
            replace=data.get("replace", {}),
            variables=data.get("variables", []),
            remove=data.get("remove", False),
        )
