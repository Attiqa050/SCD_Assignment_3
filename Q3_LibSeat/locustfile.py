from locust import HttpUser, task, between


class BookingUser(HttpUser):

    wait_time = between(1, 2)

    @task
    def book_seat(self):

        self.client.post(
            "/v1/bookings",
            json={
                "student_id": 101,
                "seat_id": 12
            }
        )