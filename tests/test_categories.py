"""
Category API Test Suite

Validates category related functionality.

Test Coverage:
1. Retrieve all categories
2. Retrieve products by category
3. Validate category filtering logic
"""

from utils.assertions import assert_status_code
import pytest


@pytest.mark.smoke
@pytest.mark.categories
def test_get_categories(api):
    """
    Test Case:
    Verify GET /products/categories.

    Validation:
    - Status should be 200
    - Response should be list
    - At least one category should exist
    """

    response = api.get_categories()

    assert_status_code(response, 200)

    categories = response.json()

    # Validate response format
    assert isinstance(categories, list), \
        "Categories response is not list"

    # Validate categories exist
    assert len(categories) > 0, \
        "No categories returned"


@pytest.mark.regression
@pytest.mark.categories
def test_products_by_category(api):
    """
    Test Case:
    Verify GET /products/category/{category}

    Validation:
    - Status should be 200
    - All returned products should belong
      to requested category
    """

    category = "electronics"

    response = api.get_products_by_category(category)

    assert_status_code(response, 200)

    products = response.json()

    # Validate category filtering
    for product in products:

        assert product["category"] == category, \
            "Product category mismatch"
