
import asyncio
import json
import time
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

statuses = ["received", "cooking", "ready"]

# Create 50 simulated orders
orders = {
    i: {"status": "received", "updated_at": time.time()}
    for i in range(1, 51)
}

# Simulate order status changes
async def simulator():
    while True:
        await asyncio.sleep(5)
        for order in orders.values():
            index = statuses.index(order["status"])
            order["status"] = statuses[(index + 1) % 3]
            order["updated_at"] = time.time()

@app.on_event("startup")
async def startup():
    asyncio.create_task(simulator())

# Variant 1: Polling
@app.get("/status")
def get_status(order_id: int = 1):
    return orders[order_id]

# Variant 2: Server-Sent Events
@app.get("/stream")
async def stream_status(order_id: int = 1):
    async def events():
        last_update = None
        while True:
            order = orders[order_id]
            if order["updated_at"] != last_update:
                last_update = order["updated_at"]
                yield f"data: {json.dumps(order)}\n\n"
            await asyncio.sleep(0.1)

    return StreamingResponse(
        events(), media_type="text/event-stream"
    )
