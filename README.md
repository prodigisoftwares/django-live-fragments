# django-live-fragments

> Automatic real-time reactivity for Django views and templates — no JavaScript, no REST API, no frontend framework required.

---

## Overview

<!-- One paragraph explaining what the library does and why it exists. -->

## How it works

<!-- Brief explanation of the SSE → HTMX → DOM update flow. Consider a simple diagram. -->

## Requirements

<!-- List Django version, Python version, and any other dependencies (e.g. HTMX). -->

## Installation

```bash
pip install django-live-fragments
```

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

```html
<!-- base.html -->
{% load live_fragments %}
{% load_live_fragments %}
```

## Usage

### Function-based view

```python
from django_live_fragments import live_fragment

@live_fragment(name="customer-list", models=[Customer])
def customer_list(request):
    return render(request, "customers/list.html", {
        "customers": Customer.objects.all()
    })
```

### Class-based view

```python
from django_live_fragments import LiveFragment

class CustomerListFragment(LiveFragment):
    models = [Customer]
    template_name = "customers/list.html"

    def get_context(self):
        return {"customers": Customer.objects.all()}
```

### Template tag

```django
{% load live_fragments %}
{% live_fragment "customer-list" %}
```

### HTML attribute syntax

```html
<div live-fragment="customer-list"></div>
```

## Configuration

| Setting | Default | Description |
|---|---|---|
| `LIVE_FRAGMENTS_URL_PREFIX` | `_fragments` | URL prefix for fragment and SSE routes |
| `LIVE_FRAGMENTS_INLINE_JS` | `False` | Inline the runtime JS instead of serving the static file |
| `LIVE_FRAGMENTS_RECONNECT_DELAY` | `3000` | SSE reconnect delay in ms |
| `LIVE_FRAGMENTS_BACKEND` | `memory` | Broadcast backend (`memory` or `redis`) |

## Backends

### Memory (default)

<!-- Suitable for development and single-worker deployments. -->

### Redis

<!-- Required for multi-process / multi-worker production deployments. -->

```python
# settings.py
LIVE_FRAGMENTS_BACKEND = "redis"
LIVE_FRAGMENTS_REDIS_URL = "redis://localhost:6379/0"
```

## Example app

<!-- Point to the example/ directory and explain how to run it. -->

```bash
cd example
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Running the tests

```bash
pip install -e ".[dev]"
pytest
```

## Design philosophy

<!-- Short section on why this exists: Django-first, server-rendered HTML, no virtual DOM, no REST API, feels like Django Admin. -->

## Non-goals

- Replacing Django or HTMX
- Building a SPA or frontend framework
- Client-side routing or state management
- Automatic ORM/query analysis
- React-style components or virtual DOM

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

<!-- License type, e.g. MIT -->
