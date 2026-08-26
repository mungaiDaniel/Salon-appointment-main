import json
from Test.test_base import BaseTestCase
from Test.helper_function import register_user, login_user


class TestAssistance(BaseTestCase):

    def test_add_employee_assistance_success(self):
        register_user(self)
        login_res = login_user(self)
        login_data = json.loads(login_res.data)
        token = login_data["value"]["access_token"]
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

        service_payload = {
            "style": "Coloring",
            "description": "Full hair coloring treatment",
            "cost": 80.00,
            "duration": 2,
        }
        self.client.post("/api/v1/stylings", data=json.dumps(service_payload), headers=headers)

        response = self.client.post("/api/v1/employee/1/1", content_type="application/json")
        self.assertIn(response.status_code, [200, 201])

    def test_get_employee_assistance_by_user_id(self):
        register_user(self)
        response = self.client.get("/api/v1/employee/1", content_type="application/json")
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(isinstance(data, list))

    def test_get_employee_assistance_nonexistent_user(self):
        response = self.client.get("/api/v1/employee/99999", content_type="application/json")
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 0)
