
import os
import unittest
from unittest.mock import patch

from app.main import get_application_info


class TestDeploymentApplication(unittest.TestCase):

    @patch.dict(os.environ, {
        "APP_ENV": "development",
        "APP_VERSION": "1.0.0"
    })
    def test_development_environment(self):
        info = get_application_info()
        self.assertEqual(info["environment"], "development")
        self.assertEqual(info["version"], "1.0.0")

    @patch.dict(os.environ, {
        "APP_ENV": "testing",
        "APP_VERSION": "1.0.0"
    })
    def test_testing_environment(self):
        info = get_application_info()
        self.assertEqual(info["environment"], "testing")

    @patch.dict(os.environ, {
        "APP_ENV": "production",
        "APP_VERSION": "1.0.0"
    })
    def test_production_environment(self):
        info = get_application_info()
        self.assertEqual(info["environment"], "production")


if __name__ == "__main__":
    unittest.main()
