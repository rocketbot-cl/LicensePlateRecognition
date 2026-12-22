import requests

POST = "POST"
GET = "GET"
DEFAULT_CONNECT_TIMEOUT = 30   # seconds to establish the connection
DEFAULT_READ_TIMEOUT = 300     # seconds to wait for POST response
DEFAULT_TIMEOUT = (DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT)

def request(method, url, timeout, service_name, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to {service_name} within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"{service_name} did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with {service_name}: {e}")

def to_seconds(timeout_value, default):
    timeout = default
    if timeout_value not in (None, ""):
        try:
            timeout = float(timeout_value)
        except ValueError:
            raise Exception("The timeout must be a number in seconds")
        if timeout <= 0:
            raise Exception("The Timeout must be greater than 0")

    return timeout