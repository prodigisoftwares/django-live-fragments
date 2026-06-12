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

Include the package URLs:

```python
# urls.py
from django.urls import path, include

urlpatterns = [
    ...
    path("_fragments/", include("django_live_fragments.urls")),
]
```
