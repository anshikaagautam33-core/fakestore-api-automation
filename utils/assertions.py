"""
Custom assertions.

Avoid repeating validation logic.
Improves readability.
"""


def assert_status_code(response, expected):

    """
    Validates response status code.

    Supports single value or list of values.
    """

    actual = response.status_code

    if isinstance(expected, list):

        assert actual in expected, \
            f"Expected one of {expected} but got {actual}"

    else:

        assert actual == expected, \
            f"Expected status {expected} but got {actual}"


def assert_response_time(response, max_seconds=2):

    time_taken = response.elapsed.total_seconds()

    assert time_taken < max_seconds, \
        f"Response too slow: {time_taken} sec"


def assert_key_present(data, key):

    assert key in data, \
        f"{key} missing in response"
