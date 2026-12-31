import io
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from check_api import check


class SmokeTest(unittest.TestCase):
    @patch("check_api.urlopen")
    def test_healthy(self, request):
        missing = HTTPError("local", 400, "missing", {}, io.BytesIO(b'{"error":"missing"}'))
        request.side_effect = [io.BytesIO(b'{"status":"ok","gemini_enabled":false}'), missing]
        self.assertFalse(check()["gemini_enabled"])

    @patch("check_api.urlopen")
    def test_bad_health(self, request):
        request.return_value = io.BytesIO(b'{"status":"loading"}')
        with self.assertRaises(ValueError):
            check()
