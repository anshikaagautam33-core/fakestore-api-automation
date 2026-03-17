"""
Pytest fixtures.

Shared test setup lives here.
"""

import pytest

from utils.api_client import FakeStoreAPI


@pytest.fixture(scope="session")
def api():

    return FakeStoreAPI()


@pytest.fixture
def product_payload():

    return {

        "title": "Automation Test Product",
        "price": 55.5,
        "description": "Created during API automation test",
        "image": "https://i.pravatar.cc",
        "category": "electronics"
    }
