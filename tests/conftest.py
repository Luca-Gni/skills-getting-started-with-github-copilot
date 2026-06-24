import copy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app

PRISTINE_ACTIVITIES = copy.deepcopy(activities)


@pytest.fixture(autouse=True)
def reset_activities_state():
    """Reset mutable in-memory activities before/after each test."""
    activities.clear()
    activities.update(copy.deepcopy(PRISTINE_ACTIVITIES))
    yield
    activities.clear()
    activities.update(copy.deepcopy(PRISTINE_ACTIVITIES))


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client
