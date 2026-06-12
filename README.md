# django-live-fragments

`django-live-fragments` adds automatic real-time reactivity to traditional Django views and templates. Register a view as a live fragment, declare which models it depends on, and the library automatically broadcasts a refresh event over Server-Sent Events whenever those models change — HTMX re-fetches and re-renders the fragment in the browser with no JavaScript, no REST API, and no frontend framework required.

## Requirements

- Python 3.10+
- Django 4.2+

## Installation

```bash
pip install django-live-fragments
```

Add the app to `INSTALLED_APPS` and include the fragment URLs:

```python
# settings.py
INSTALLED_APPS = [
    ...
    "django_live_fragments",
]
```

```python
# urls.py
from django.urls import path, include

urlpatterns = [
    ...
    path("_fragments/", include("django_live_fragments.urls")),
]
```

## Defining a Live Fragment

Use the `@live_fragment` decorator to register a view as a live fragment. Pass the fragment's name and the models it depends on:

```python
from django_live_fragments import live_fragment
from myapp.models import Customer

@live_fragment(name="customer-list", models=[Customer])
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "customers/list.html", {"customers": customers})
```

The decorator does two things automatically:

1. **Registers** the fragment in the registry under the given name, recording which models it depends on.
2. **Generates a URL** for the fragment at `_fragments/<name>/` (e.g. `_fragments/customer-list/`). HTMX will use this URL to re-fetch the fragment when a refresh event arrives.

The decorated function is still a normal Django view — it can be called, tested, and routed independently.

### Multiple model dependencies

A fragment can declare more than one model. It will refresh whenever any of them changes:

```python
@live_fragment(name="order-summary", models=[Order, Customer])
def order_summary(request):
    ...
```

## Fragment Registry

The `registry` singleton tracks all live fragments and their model dependencies. The `@live_fragment` decorator populates it automatically, but you can also query it directly.

```python
from django_live_fragments.registry import registry
```

### `get(name)`

Returns the `FragmentDefinition` for the given name, or `None` if not found.

```python
fragment = registry.get("customer-list")
# fragment.name   → "customer-list"
# fragment.view   → <function customer_list>
# fragment.models → [Customer]
```

### `get_fragments_for_model(model)`

Returns all registered fragments that depend on a given model. Used internally when a model's `post_save` / `post_delete` signal fires to know which fragments need refreshing.

```python
fragments = registry.get_fragments_for_model(Customer)
```

### `register(name, view, models)`

Registers a view function as a live fragment directly, without using the decorator. Raises `ValueError` if the name is already taken. Prefer the `@live_fragment` decorator — this method is for advanced use cases.

```python
registry.register("customer-list", customer_list, models=[Customer])
```
