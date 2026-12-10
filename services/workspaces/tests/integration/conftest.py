import pytest

from webtest import TestApp

from services.workspaces.app.wsgi import App

@pytest.fixture
def config():
    return TestApp(App())