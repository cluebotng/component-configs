import io
import shlex
from typing import Literal

from invoke import Result

from component_configs.settings import EMIT_LOG_MESSAGES, TOOL_BASE_DIR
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

    def log(self, message: str) -> None:
        print(f"[{self.name}] {message}")

    def toolforge(self, *args: str, format: Literal["json"] | None = None, **kwargs) -> Result:
        if format == "json":
            args = (*args, "--json")
        return self.ssh.run(f"XDG_CONFIG_HOME={shlex.quote(str(self.home))} toolforge {shlex.join(args)}", **kwargs)

    def dologmsg(self, message: str) -> None:
        if EMIT_LOG_MESSAGES:
            self.ssh.bash(
                "cat > /dev/tcp/wm-bot.wm-bot.wmcloud.org/64835",
                hide="both",
                warn=True,
                in_stream=io.StringIO(f"#wikimedia-cloud-feed !log tools.{self.name} {message}\n"),
            )
