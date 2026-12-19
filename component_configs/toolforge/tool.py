import io

from component_configs.settings import EMIT_LOG_MESSAGES, TOOL_BASE_DIR
from component_configs.toolforge.api import create_client
from component_configs.toolforge.api_client import AuthenticatedClient
from component_configs.toolforge.builds import Builds
from component_configs.toolforge.components import Components
from component_configs.toolforge.envvars import Envvars
from component_configs.toolforge.files import Files
from component_configs.toolforge.jobs import Jobs
from component_configs.toolforge.kubernetes import Kubernetes
from component_configs.toolforge.ssh import Ssh


class Tool:
    def __init__(self, name: str):
        self.name = name
        self.home = TOOL_BASE_DIR / name
        self.ssh = Ssh(self)
        self.builds = Builds(self)
        self.components = Components(self)
        self.envvars = Envvars(self)
        self.files = Files(self)
        self.jobs = Jobs(self)
        self.kubernetes = Kubernetes(self)

        self._client_cert: str | None = None
        self._client_key: str | None = None
        self._api: AuthenticatedClient | None = None

    @property
    def api(self) -> AuthenticatedClient:
        if self._api is None:
            self._client_cert = self.ssh.read_file(self.home / ".toolskube" / "client.crt")
            self._client_key = self.ssh.read_file(self.home / ".toolskube" / "client.key")

            if self._client_cert is None or self._client_key is None:
                raise RuntimeError(f"Failed to load the client certificate for {self.name}")

            self._api = create_client(self._client_cert, self._client_key)
        return self._api

    def log(self, message: str) -> None:
        print(f"[{self.name}] {message}")

    def dologmsg(self, message: str) -> None:
        if EMIT_LOG_MESSAGES:
            self.ssh.bash(
                "cat > /dev/tcp/wm-bot.wm-bot.wmcloud.org/64835",
                hide="both",
                warn=True,
                in_stream=io.StringIO(f"#wikimedia-cloud-feed !log tools.{self.name} {message}\n"),
            )
