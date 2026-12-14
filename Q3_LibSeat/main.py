
from fastapi import FastAPI
from pydantic import BaseModel
from queue import Queue
from threading import Thread
import time

app = FastAPI()

# Same booking input for both endpoints
class Booking(BaseModel):
    student_id: int
    seat_id: int


# Thread-safe queue for pending bookings
booking_queue = Queue()


# Simulate the slow confirmation step
def confirm_booking(booking):
    time.sleep(0.3)
    print(f"Booking confirmed: {booking}")


# Background worker processes queued bookings
def background_worker():
    while True:
        booking = booking_queue.get()

        try:
            confirm_booking(booking)
        finally:
            booking_queue.task_done()


# Start the background worker thread
worker = Thread(target=background_worker, daemon=True)
worker.start()


# Version 1: Synchronous booking
@app.post("/v1/bookings")
def create_booking_v1(booking: Booking):

    # Wait for confirmation before responding
    confirm_booking(booking)

    return {"status": "confirmed"}


# Version 2: Asynchronous booking
@app.post("/v2/bookings")
def create_booking_v2(booking: Booking):

    # Add booking to the thread-safe queue
    booking_queue.put(booking)

    # Return without waiting for confirmation
    return {"status": "received"}
