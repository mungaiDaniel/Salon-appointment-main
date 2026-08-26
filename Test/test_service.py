import json

from Test.test_base import BaseTestCase
from Test.helper_function import login_user, register_user


class TestService(BaseTestCase):

    def test_create_service(self):
        register_user(self)
        response = login_user(self)
        result = json.loads(response.data)
        self.assertIn("access_token", result["value"])
        new_services = {
            "style": "blowdry",
            "description": (
                "straightening is the art of blow drying"
                " your hair with hot iron to straighten it"
            ),
            "cost": 34.50,
            "duration": 2,
        }
        token = result["value"]["access_token"]

        response = self.client.post(
            "/api/v1/stylings",
            data=json.dumps(new_services),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        self.assertIn(response.status_code, [200, 201])

    def test_get_all_services(self):
        response = self.client.get("/api/v1/stylings", content_type="application/json")
        self.assertEqual(response.status_code, 200)

    def test_get_one_service(self):
        register_user(self)
        response = login_user(self)
        result = json.loads(response.data)
        self.assertIn("access_token", result["value"])
        new_services = {
            "style": "blowdry",
            "description": (
                "straightening is the art of blow drying"
                " your hair with hot iron to straighten it"
            ),
            "cost": 34.50,
            "duration": 2,
        }
        token = result["value"]["access_token"]

        self.client.post(
            "/api/v1/stylings",
            data=json.dumps(new_services),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )

        response2 = self.client.get("/api/v1/stylings/1", content_type="application/json")
        self.assertEqual(response2.status_code, 200)

    def test_update_service(self):
        register_user(self)
        response = login_user(self)
        result = json.loads(response.data)
        self.assertIn("access_token", result["value"])
        new_services = {
            "style": "blowdry",
            "description": (
                "straightening is the art of blow drying"
                " your hair with hot iron to straighten it"
            ),
            "cost": 34.50,
            "duration": 2,
        }
        token = result["value"]["access_token"]

        self.client.post(
            "/api/v1/stylings",
            data=json.dumps(new_services),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        update_service = {
            "style": "treatment",
            "description": (
                "straightening is the art of blow drying"
                " your hair with hot iron to straighten it"
            ),
            "cost": 1000.50,
            "duration": 3,
        }

        response2 = self.client.put(
            "/api/v1/stylings/1",
            data=json.dumps(update_service),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        self.assertEqual(response2.status_code, 200)

    def test_get_nonexistent_service(self):
        response = self.client.get("/api/v1/stylings/99999", content_type="application/json")
        self.assertEqual(response.status_code, 404)

    def test_create_service_unauthorized(self):
        new_services = {
            "style": "blowdry",
            "description": "blow drying hair",
            "cost": 34.50,
            "duration": 2,
        }
        response = self.client.post(
            "/api/v1/stylings", data=json.dumps(new_services), content_type="application/json"
        )
        self.assertEqual(response.status_code, 401)

    def test_update_nonexistent_service(self):
        register_user(self)
        response = login_user(self)
        result = json.loads(response.data)
        token = result["value"]["access_token"]
        update_service = {
            "style": "treatment",
            "description": "treatment",
            "cost": 100.0,
            "duration": 1,
        }
        response2 = self.client.put(
            "/api/v1/stylings/99999",
            data=json.dumps(update_service),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        self.assertEqual(response2.status_code, 404)

    def test_delete_nonexistent_service(self):
        register_user(self)
        response = login_user(self)
        result = json.loads(response.data)
        token = result["value"]["access_token"]
        response2 = self.client.delete(
            "/api/v1/stylings/99999",
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        self.assertEqual(response2.status_code, 404)
