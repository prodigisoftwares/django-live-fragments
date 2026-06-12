from django.urls import path
from . import urls as _urls
from .registry import registry


def live_fragment(name: str, models: list[type]):
    def decorator(view_func):
        registry.register(name, view_func, models)
        _urls.urlpatterns.append(
            path(f"_fragments/{name}/", view_func, name=f"live_fragment_{name.replace('-', '_')}")
        )
        return view_func
    return decorator
