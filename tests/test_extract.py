import json
import os
import unittest
from unittest.mock import patch

from extract import build_connection_string, extraire_donnees


class FakeResponse:
    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return json.dumps(
            {"bitcoin": {"usd": 60000}, "ethereum": {"usd": 3000}}
        ).encode("utf-8")


class CryptoExtractionTests(unittest.TestCase):
    @patch("extract.urllib.request.urlopen", return_value=FakeResponse())
    def test_extract_returns_both_prices(self, mocked_urlopen):
        result = extraire_donnees()
        self.assertIsNotNone(result)
        self.assertEqual(result[0:2], (60000, 3000))
        mocked_urlopen.assert_called_once()

    @patch.dict(os.environ, {"SQL_SERVER": "localhost", "SQL_DATABASE": "CryptoDB"}, clear=True)
    def test_connection_string_uses_environment(self):
        value = build_connection_string()
        self.assertIn("SERVER=localhost", value)
        self.assertIn("DATABASE=CryptoDB", value)
        self.assertNotIn("DESKTOP-", value)

    @patch.dict(os.environ, {}, clear=True)
    def test_missing_server_is_rejected(self):
        with self.assertRaises(ValueError):
            build_connection_string()


if __name__ == "__main__":
    unittest.main()
