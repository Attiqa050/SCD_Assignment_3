
import json
import time
import random
from locust import HttpUser, task, constant, between


# Variant 1: Polling
class PollingUser(HttpUser):

    wait_time = constant(2)

    def on_start(self):
        self.order_id = random.randint(1, 50)

    @task
    def polling(self):
        response = self.client.get(
            f"/status?order_id={self.order_id}",
            name="/status"
        )

        if response.status_code == 200:
            data = response.json()
            delay = (time.time() - data["updated_at"]) * 1000

            self.environment.events.request.fire(
                request_type="DELAY",
                name="Polling staleness",
                response_time=delay,
                response_length=0,
                exception=None
            )


# Variant 2: Server-Sent Events
class SSEUser(HttpUser):

    wait_time = between(1, 2)

    def on_start(self):
        self.order_id = random.randint(1, 50)

    @task
    def streaming(self):
        with self.client.get(
            f"/stream?order_id={self.order_id}",
            name="/stream",
            stream=True,
            timeout=10,
            catch_response=True
        ) as response:

            if response.status_code != 200:
                response.failure("Connection failed")
                return

            count = 0

            for line in response.iter_lines(chunk_size=1):
                if line.startswith(b"data: "):
                    data = json.loads(line[6:])
                    count += 1

                    # Ignore the initial snapshot
                    if count > 1:
                        delay = (
                            time.time() - data["updated_at"]
                        ) * 1000

                        self.environment.events.request.fire(
                            request_type="DELAY",
                            name="SSE staleness",
                            response_time=delay,
                            response_length=0,
                            exception=None
                        )

                    if count >= 3:
                        break
