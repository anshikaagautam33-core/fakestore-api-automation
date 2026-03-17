"""
Product API Test Suite

This module validates core product functionality of FakeStore API.

Test Coverage:
1. Retrieve all products and validate structure
2. Retrieve single product by ID
3. Create new product
4. Validate response structure using schema
5. Validate response performance

Design Notes:
Tests use reusable assertions and schema validation to
ensure maintainability and readability.
"""

import pytest
from jsonschema import validate

from utils.assertions import (
    assert_status_code,
    assert_response_time,
    assert_key_present
)

from utils.schemas import PRODUCT_SCHEMA


@pytest.mark.smoke
@pytest.mark.products
def test_get_all_products(api):
    """
    Test Case:
    Verify GET /products returns valid product list.

    Validation:
    - Status code should be 200
    - Response should be list
    - Product structure should match schema
    - Response time should be acceptable
    """

    response = api.get_all_products()

    # Validate response status
    assert_status_code(response, 200)

    # Validate performance
    assert_response_time(response)

    data = response.json()

    # Validate response type
    assert isinstance(data, list), \
        "Products response is not a list"

    # Validate schema of first product
    validate(
        instance=data[0],
        schema=PRODUCT_SCHEMA
    )


@pytest.mark.regression
@pytest.mark.products
@pytest.mark.parametrize(
    "product_id",
    [1, 2, 3]
)
def test_get_single_product(api, product_id):
    """
    Test Case:
    Verify GET /products/{id} returns correct product.

    Validation:
    - Status code should be 200
    - Returned product ID should match request
    - Required fields should exist

    Parametrization used to validate multiple IDs.
    """

    response = api.get_product(product_id)

    assert_status_code(response, 200)

    product = response.json()

    # Validate correct product returned
    assert product["id"] == product_id, \
        "Returned wrong product"

    # Validate important fields exist
    assert_key_present(product, "title")

    assert_key_present(product, "price")


@pytest.mark.regression
@pytest.mark.products
def test_create_product(api, product_payload):
    """
    Test Case:
    Verify POST /products creates product.

    Validation:
    - Status should be 200
    - Response should contain ID
    - Title should match request payload

    Note:
    FakeStore API does not persist data,
    but returns simulated response.
    """

    response = api.create_product(product_payload)

    assert response.status_code in [200, 201]

    data = response.json()

    # Validate ID generated
    assert_key_present(data, "id")

    # Validate data consistency
    assert data["title"] == product_payload["title"], \
        "Product title mismatch"
