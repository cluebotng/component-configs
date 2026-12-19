import dataclasses
from typing import Any


@dataclasses.dataclass
class NetworkPolicyPodIngress:
    name: str

    def as_kubernetes_object(self) -> dict[str, Any]:
        return {"podSelector": {"matchLabels": {"app.kubernetes.io/name": self.name}}}

    @staticmethod
    def from_values(data: dict[str, Any]) -> "NetworkPolicyPodIngress":
        return NetworkPolicyPodIngress(name=data["pod"])


@dataclasses.dataclass
class NetworkPolicyNamespaceIngress:
    name: str

    def as_kubernetes_object(self) -> dict[str, Any]:
        return {"namespaceSelector": {"matchLabels": {"name": self.name}}}

    @staticmethod
    def from_values(data: dict[str, Any]) -> "NetworkPolicyNamespaceIngress":
        return NetworkPolicyNamespaceIngress(name=data["namespace"])


@dataclasses.dataclass
class NetworkPolicy:
    name: str
    match: str
    allow: list[NetworkPolicyPodIngress | NetworkPolicyNamespaceIngress]
    delete: bool

    @property
    def kubernetes_type(self) -> str:
        return "NetworkPolicy"

    def __str__(self) -> str:
        return f"NetworkPolicy(name={self.name})"

    def as_kubernetes_object(self) -> dict[str, Any]:
        return {
            "apiVersion": "networking.k8s.io/v1",
            "kind": "NetworkPolicy",
            "metadata": {
                "name": self.name,
            },
            "spec": {
                "podSelector": {
                    "matchLabels": {
                        "app.kubernetes.io/name": self.match,
                    },
                },
                "ingress": [{"from": [entry.as_kubernetes_object() for entry in self.allow]}],
            },
        }

    @staticmethod
    def from_values(data: dict[str, Any]) -> "NetworkPolicy":
        should_delete = data.get("delete", False)

        allow_from = []
        if not should_delete:
            for entry in data.get("allow", []):
                if "namespace" in entry:
                    allow_from.append(NetworkPolicyNamespaceIngress.from_values(entry))
                elif "pod" in entry:
                    allow_from.append(NetworkPolicyPodIngress.from_values(entry))

        return NetworkPolicy(
            name=data["name"],
            match=data["match"],
            allow=allow_from,
            delete=should_delete,
        )
