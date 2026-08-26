import unittest
from main import create_app
from app.database.database import db
from config import TestingConfig


class BaseTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app(TestingConfig)
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.client = self.app.test_client()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_app_is_testing(self):
        self.assertTrue(self.app.config["TESTING"])


if __name__ == "__main__":
    unittest.main()
