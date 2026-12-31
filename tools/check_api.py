import json
from urllib.error import HTTPError
from urllib.request import urlopen


def check(base="http://127.0.0.1:5000"):
    with urlopen(base + "/health", timeout=10) as response:
        health = json.load(response)
    if health.get("status") != "ok" or not isinstance(health.get("gemini_enabled"), bool):
        raise ValueError("Unexpected health response")
    try:
        with urlopen(base + "/analyze", data=b"", timeout=10):
            raise ValueError("Empty upload accepted")
    except HTTPError as error:
        with error:
            if error.code != 400 or not json.load(error).get("error"):
                raise ValueError("Expected a JSON upload error") from error
    return health


if __name__ == "__main__":
    print(check())
