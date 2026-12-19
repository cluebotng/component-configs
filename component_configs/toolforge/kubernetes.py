import io
from typing import Any

import yaml

from component_configs.kubernetes import NetworkPolicy
from component_configs.toolforge.base import ToolforgeComponent


class Kubernetes(ToolforgeComponent):
    def apply(self, kubernetes_obj: dict[str, Any]) -> bool:
        ret = self.tool.ssh.kubectl("apply", "-f-", in_stream=io.StringIO(yaml.dump(kubernetes_obj)))
        if ret.exited != 0:
            self.tool.log(f"kubectl apply failed: {ret.stdout} / {ret.stderr}")
        return ret.exited == 0

    def delete(self, obj_type: str, obj_name: str) -> bool:
        ret = self.tool.ssh.kubectl("delete", obj_type, obj_name)
        if ret.exited != 0 and "Error from server (NotFound)" not in ret.stderr:
            self.tool.log(f"kubectl delete failed: {ret.stdout} / {ret.stderr}")
            return False
        return True

    def delete_all(self, obj_type: str) -> bool:
        self.tool.log(f"Removing all {obj_type} objects")
        ret = self.tool.ssh.kubectl("delete", "--all", obj_type)
        if ret.exited != 0:
            self.tool.log(f"kubectl delete failed: {ret.stdout} / {ret.stderr}")
        return ret.exited == 0

    def ensure(self, obj: NetworkPolicy) -> bool:
        if obj.delete:
            self.tool.log(f"Removing {obj}")
            return self.delete(obj.kubernetes_type, obj.name)

        self.tool.log(f"Applying {obj}")
        return self.apply(obj.as_kubernetes_object())
