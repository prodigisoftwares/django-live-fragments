from dataclasses import dataclass
from typing import Callable


@dataclass
class FragmentDefinition:
    name: str
    view: Callable
    models: list[type]


class FragmentRegistry:
    def __init__(self):
        self._fragments: dict[str, FragmentDefinition] = {}

    def register(self, name: str, view: Callable, models: list[type]) -> None:
        if name in self._fragments:
            raise ValueError(f"Fragment '{name}' is already registered.")
        self._fragments[name] = FragmentDefinition(name=name, view=view, models=list(models))

    def get(self, name: str) -> FragmentDefinition | None:
        return self._fragments.get(name)

    def get_fragments_for_model(self, model: type) -> list[FragmentDefinition]:
        return [f for f in self._fragments.values() if model in f.models]


registry = FragmentRegistry()
