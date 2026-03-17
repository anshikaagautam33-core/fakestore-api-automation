"""
Response schemas.

Used to validate structure of API responses.
"""

PRODUCT_SCHEMA = {

    "type": "object",
    "properties": {
        "id": {"type": "number"},
        "title": {"type": "string"},
        "price": {"type": "number"},
        "description": {"type": "string"},
        "category": {"type": "string"},
        "image": {"type": "string"},
        "rating": {"type": "object"}
    },

    "required": [
        "id",
        "title",
        "price",
        "category",
        "image"
    ]
}
