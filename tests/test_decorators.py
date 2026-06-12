import pytest
import django_live_fragments.decorators as decorators_module
import django_live_fragments.urls as urls_module
from django_live_fragments.decorators import live_fragment
from django_live_fragments.registry import FragmentRegistry


class ModelA:
    pass


class ModelB:
    pass


@pytest.fixture(autouse=True)
def fresh_registry(monkeypatch):
    reg = FragmentRegistry()
    monkeypatch.setattr(decorators_module, "registry", reg)
    return reg


@pytest.fixture(autouse=True)
def fresh_urlpatterns(monkeypatch):
    patterns = []
    monkeypatch.setattr(urls_module, "urlpatterns", patterns)
    return patterns


def test_decorated_function_is_callable_view(fresh_registry):
    @live_fragment("my-fragment", [ModelA])
    def my_view(request):
        return "response"

    assert callable(my_view)
    assert my_view("fake-request") == "response"


def test_fragment_registered_under_correct_name(fresh_registry):
    @live_fragment("my-fragment", [ModelA])
    def my_view(request):
        pass

    frag = fresh_registry.get("my-fragment")
    assert frag is not None
    assert frag.name == "my-fragment"
    assert frag.view is my_view


def test_correct_models_stored(fresh_registry):
    @live_fragment("my-fragment", [ModelA, ModelB])
    def my_view(request):
        pass

    assert fresh_registry.get("my-fragment").models == [ModelA, ModelB]


def test_url_generated_in_expected_format(fresh_urlpatterns):
    @live_fragment("my-fragment", [ModelA])
    def my_view(request):
        pass

    assert len(fresh_urlpatterns) == 1
    assert str(fresh_urlpatterns[0].pattern) == "_fragments/my-fragment/"
    assert fresh_urlpatterns[0].name == "live_fragment_my_fragment"
