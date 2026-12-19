import io
import shlex
from pathlib import PosixPath
from typing import TYPE_CHECKING

from fabric import Config, Connection
from invoke import Result

from component_configs.settings import TOOLFORGE_SSH_HOST

if TYPE_CHECKING:
    from component_configs.toolforge.tool import Tool


class Ssh:
    def __init__(self, tool: "Tool"):
        self.tool = tool
        self.connection = Connection(
            TOOLFORGE_SSH_HOST,
            config=Config(overrides={"sudo": {"user": f"tools.{tool.name}", "prefix": "/usr/bin/sudo -ni"}}),
        )

    def run(self, command: str, **kwargs) -> Result:
        return self.connection.sudo(command, **kwargs)

    def bash(self, script: str, **kwargs) -> Result:
        return self.run(f"bash -c {shlex.quote(script)}", **kwargs)

    def read_file(self, path: PosixPath) -> str | None:
        ret = self.run(f"cat {shlex.quote(str(path))}", hide="both", warn=True)
        return ret.stdout if ret.exited == 0 else None

    def write_file(self, path: PosixPath, content: str, mode: str) -> bool:
        quoted_path = shlex.quote(str(path))
        ret = self.bash(
            f"install -D -m {shlex.quote(str(mode))} /dev/null {quoted_path} && cat > {quoted_path}",
            hide="both",
            warn=True,
            in_stream=io.StringIO(content),
        )
        if ret.exited != 0:
            self.tool.log(f"Writing {path} failed: {ret.stdout} / {ret.stderr}")
        return ret.exited == 0

    def remove_file(self, path: PosixPath) -> None:
        self.run(f"rm -f {shlex.quote(str(path))}", hide="both")

    def kubectl(self, *args: str, **kwargs) -> Result:
        return self.run(f"kubectl {shlex.join(args)}", **({"hide": "both", "warn": True} | kwargs))
