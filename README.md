# FakeStore API Automation Framework

## Overview

This project demonstrates API test automation using:

Python  
Pytest  
Requests  
JSON Schema validation  

The framework is designed using reusable components to ensure maintainability and scalability.

---

## Project Design

Framework follows layered design:
Tests → API Client → Utilities → Config
This keeps tests clean and reusable.

---

## Features

API client abstraction
Reusable fixtures
Custom assertions
Schema validation
Negative testing
Logging
Parametrized tests

---

## Setup Instructions

Clone repository:
git clone <repo url>
Navigate:
cd fakestore-api-automation
Install dependencies:
pip install -r requirements.txt

---

## Run Tests

pytest
Verbose: pytest -v

---

## Test Scenarios Covered

GET /products
GET /products/{id}
POST /products
GET categories
GET by category
Negative tests

---

## Future Improvements

CI integration
Docker execution
Allure reporting
Performance checks

---

## Author

API automation assignment submission.

# How to run
pip install -r requirements.txt
pytest
