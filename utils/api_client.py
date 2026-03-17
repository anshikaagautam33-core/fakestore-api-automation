"""
Reusable API client.

All HTTP interactions go through this class.
Makes tests clean and maintainable.
"""

import requests

from utils.config import BASE_URL, REQUEST_TIMEOUT

from utils.logger import get_logger


logger = get_logger()


class FakeStoreAPI:

    def __init__(self):

        # Using session improves performance
        self.session = requests.Session()

        self.session.headers.update({
            "Content-Type": "application/json"
        })

    def get(self, endpoint):

        url = BASE_URL + endpoint

        logger.info(f"GET Request → {url}")

        response = self.session.get(
            url,
            timeout=REQUEST_TIMEOUT
        )

        logger.info(f"Response Code → {response.status_code}")

        return response

    def post(self, endpoint, payload):

        url = BASE_URL + endpoint

        logger.info(f"POST Request → {url}")

        response = self.session.post(
            url,
            json=payload,
            timeout=REQUEST_TIMEOUT
        )

        logger.info(f"Response Code → {response.status_code}")

        return response

    def get_all_products(self):

        return self.get("/products")

    def get_product(self, product_id):

        return self.get(f"/products/{product_id}")

    def create_product(self, payload):

        return self.post("/products", payload)

    def get_categories(self):

        return self.get("/products/categories")

    def get_products_by_category(self, category):

        return self.get(f"/products/category/{category}")
