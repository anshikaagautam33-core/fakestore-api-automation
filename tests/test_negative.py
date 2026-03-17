"""
Negative Test Suite

Validates API behavior for invalid inputs.

Test Coverage:
1. Invalid product ID
2. Invalid string product ID
3. Invalid category filtering

Purpose:
Ensure API handles unexpected inputs gracefully.
"""

from utils.assertions import assert_status_code
import pytest


@pytest.mark.negative
def test_invalid_product_id(api):
    """
    Test Case:
    Verify API behavior for non-existing product ID.

    Validation:
    - API should not crash
    - Should return safe response
    - Status typically 200 or 404
    """

    response = api.get_product(999999)

    assert response.status_code in [200, 404], \
        "Unexpected status code"


@pytest.mark.negative
def test_string_product_id(api):
    """
    Test Case:
    Verify API behavior when product ID is invalid string.

    FakeStore limitation:
    Returns 200 with empty response instead of error.

    Validation:
    - Response should not crash
    - Should handle empty response safely
    """

    response = api.get_product("abc")

    assert_status_code(response, 200)

    # Handle empty / invalid JSON safely
    try:
        data = response.json()
    except:
        data = {}

    assert data == {} or data is None


@pytest.mark.negative
def test_invalid_category(api):
    """
    Test Case:
    Verify filtering with invalid category.

    Validation:
    - Should return empty list or error
    - Should not crash API
    """

    response = api.get_products_by_category(
        "invalidcategory"
    )

    assert response.status_code in [200, 404], \
        "Unexpected response"
