from component_configs.toolforge.api import unwrap
from component_configs.toolforge.api_client.api.envvars import envvars_create, envvars_list
from component_configs.toolforge.api_client.models import EnvvarsEnvvar, EnvvarsGetResponse, EnvvarsListResponse
from component_configs.toolforge.base import ToolforgeComponent


class Envvars(ToolforgeComponent):
    def list(self) -> dict[str, str]:
        response = unwrap(envvars_list.sync_detailed(self.tool.name, client=self.tool.api), EnvvarsListResponse)
        return {envvar.name: envvar.value for envvar in response.envvars or []}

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
        unwrap(
            envvars_create.sync_detailed(
                self.tool.name, client=self.tool.api, body=EnvvarsEnvvar(name=name, value=value)
            ),
            EnvvarsGetResponse,
        )
