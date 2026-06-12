from django.conf import settings


def pytest_configure(config):
    settings.configure(
        DATABASES={},
        INSTALLED_APPS=["django_live_fragments"],
        USE_TZ=True,
        DEFAULT_AUTO_FIELD="django.db.models.BigAutoField",
    )
