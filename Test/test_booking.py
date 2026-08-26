import json
from Test.test_base import BaseTestCase
from Test.helper_function import register_user, login_user


class TestBooking(BaseTestCase):

    def test_create_booking_success(self):
        register_user(self)
        login_res = login_user(self)
        login_data = json.loads(login_res.data)
        token = login_data["value"]["access_token"]
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

        # Create service first
        service_payload = {
            "style": "Manicure",
            "description": "Nail trimming and polishing",
            "cost": 25.00,
            "duration": 1,
        }
        self.client.post("/api/v1/stylings", data=json.dumps(service_payload), headers=headers)

        # Create booking
        booking_payload = {
            "date": "2026-09-10 10:00:00",
            "employee_id": 1,
            "service_id": 1,
            "user_id": 1,
        }
        response = self.client.post(
            "/api/v1/booking", data=json.dumps(booking_payload), headers=headers
        )
        self.assertIn(response.status_code, [200, 201])

    def test_get_all_bookings(self):
        response = self.client.get("/api/v1/booking", content_type="application/json")
        self.assertEqual(response.status_code, 200)

    def test_get_one_booking(self):
        register_user(self)
        login_res = login_user(self)
        login_data = json.loads(login_res.data)
        token = login_data["value"]["access_token"]
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

        service_payload = {
            "style": "Pedicure",
            "description": "Foot care and nail polish",
            "cost": 30.00,
            "duration": 1,
        }
        self.client.post("/api/v1/stylings", data=json.dumps(service_payload), headers=headers)

        booking_payload = {
            "date": "2026-09-11 11:00:00",
            "employee_id": 1,
            "service_id": 1,
            "user_id": 1,
        }
        self.client.post("/api/v1/booking", data=json.dumps(booking_payload), headers=headers)

        response = self.client.get("/api/v1/booking/1", content_type="application/json")
        self.assertEqual(response.status_code, 200)

    def test_create_booking_unauthorized(self):
        booking_payload = {"date": "2026-09-10 10:00:00", "employee_id": 1, "service_id": 1}
        response = self.client.post(
            "/api/v1/booking", data=json.dumps(booking_payload), content_type="application/json"
        )
        self.assertEqual(response.status_code, 401)

    def test_create_booking_nonexistent_service(self):
        register_user(self)
        login_res = login_user(self)
        login_data = json.loads(login_res.data)
        token = login_data["value"]["access_token"]
        headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

        booking_payload = {"date": "2026-09-10 10:00:00", "employee_id": 1, "service_id": 99999}
        response = self.client.post(
            "/api/v1/booking", data=json.dumps(booking_payload), headers=headers
        )
        self.assertEqual(response.status_code, 404)
