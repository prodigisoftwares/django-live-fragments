import pytest
from django_live_fragments.registry import FragmentRegistry


class ModelA:
    pass


class ModelB:
    pass


def view_a(request):
    pass


def view_b(request):
    pass


@pytest.fixture
def reg():
    return FragmentRegistry()


def test_register_and_retrieve_by_name(reg):
    reg.register("frag-a", view_a, [ModelA])
    result = reg.get("frag-a")
    assert result is not None
    assert result.name == "frag-a"
    assert result.view is view_a
    assert result.models == [ModelA]


def test_get_unknown_name_returns_none(reg):
    assert reg.get("does-not-exist") is None


def test_get_fragments_for_model(reg):
    reg.register("frag-a", view_a, [ModelA])
    reg.register("frag-b", view_b, [ModelB])
    reg.register("frag-ab", view_a, [ModelA, ModelB])

    result = reg.get_fragments_for_model(ModelA)
    names = {f.name for f in result}
    assert names == {"frag-a", "frag-ab"}


def test_get_fragments_for_model_no_match(reg):
    reg.register("frag-a", view_a, [ModelA])
    assert reg.get_fragments_for_model(ModelB) == []


def test_duplicate_registration_raises(reg):
    reg.register("frag-a", view_a, [ModelA])
    with pytest.raises(ValueError, match="frag-a"):
        reg.register("frag-a", view_b, [ModelB])


def test_no_cross_contamination_between_registrations(reg):
    reg.register("frag-a", view_a, [ModelA])
    reg.register("frag-b", view_b, [ModelB])

    a = reg.get("frag-a")
    b = reg.get("frag-b")

    assert a.name == "frag-a"
    assert a.models == [ModelA]
    assert b.name == "frag-b"
    assert b.models == [ModelB]

    assert reg.get_fragments_for_model(ModelA) == [a]
    assert reg.get_fragments_for_model(ModelB) == [b]
