from component_configs.files import StaticFile
from component_configs.toolforge.base import ToolforgeComponent


class Files(ToolforgeComponent):
    def ensure(self, static_file: StaticFile) -> bool:
        target_path = self.tool.home / static_file.target

        if static_file.remove:
            self.tool.log(f"Removing {target_path}")
            self.tool.ssh.remove_file(target_path)
            return True

        data = self.tool.envvars.get(static_file.variables)
        if data is None:
            return False

        self.tool.log(f"Writing {static_file.source} to {target_path} ({static_file.mode})")
        return self.tool.ssh.write_file(target_path, static_file.render(data), static_file.mode)
