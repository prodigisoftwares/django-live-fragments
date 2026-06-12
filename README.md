# django-live-fragments

`django-live-fragments` adds automatic real-time reactivity to traditional Django views and templates. Register a view as a live fragment, declare which models it depends on, and the library automatically broadcasts a refresh event over Server-Sent Events whenever those models change — HTMX re-fetches and re-renders the fragment in the browser with no JavaScript, no REST API, and no frontend framework required.

## Requirements

- Python 3.10+
- Django 4.2+

## Installation

```bash
pip install django-live-fragments
```

Add the app to `INSTALLED_APPS`:

```python
# settings.py
INSTALLED_APPS = [
    ...
    "django_live_fragments",
]
```

## Fragment Registry

The `registry` singleton tracks all live fragments and their model dependencies. You interact with it directly when wiring up fragments before the higher-level decorator API is used.

```python
from django_live_fragments.registry import registry
```

### `register(name, view, models)`

Registers a view function as a live fragment. Raises `ValueError` if the name is already taken.

```python
def customer_list(request):
    ...

registry.register("customer-list", customer_list, models=[Customer])
```

### `get(name)`

Returns the `FragmentDefinition` for the given name, or `None` if not found.

```python
fragment = registry.get("customer-list")
```

### `get_fragments_for_model(model)`

Returns all registered fragments that depend on a given model. Used internally when a model's `post_save` / `post_delete` signal fires to know which fragments need refreshing.

```python
fragments = registry.get_fragments_for_model(Customer)
```

Include the package URLs:

```python
# urls.py
from django.urls import path, include

urlpatterns = [
    ...
    path("_fragments/", include("django_live_fragments.urls")),
]
```
