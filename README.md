# SCD Assignment 3

## Introduction

This repository contains the Python code and load testing
scripts for Question 3 and Question 4.

## Requirements

- Python
- FastAPI
- Uvicorn
- Locust

## Installation

Open the terminal and install the required libraries:

python -m pip install fastapi uvicorn locust

## Question 3 - LibSeat Booking System

This project compares two booking methods:

- V1: Confirmation is performed inside the request.
- V2: Confirmation is performed by a background worker.

### How to Run the Application

1. Open the terminal.
2. Run the following commands:

cd Q3_LibSeat
python -m uvicorn main:app --port 8000

3. Open the following URL in the browser:

http://127.0.0.1:8000/docs

### How to Run Load Testing

1. Open another terminal in the Q3_LibSeat folder.
2. Run the following command:

python -m locust -f locustfile.py --web-host 127.0.0.1

3. Open http://127.0.0.1:8089 in the browser.
4. Enter the following test settings:

- Host: http://127.0.0.1:8000
- Number of users: 100 and 200
- Spawn rate: 10
- Run time: 60s

5. Test each user count separately.
6. Test both /v1/bookings and /v2/bookings by changing
   the endpoint in locustfile.py and restarting Locust.
7. Record the p95 response time and failures.

## Question 4 - CampusEats Order Status

This project compares two methods for order status updates:

- Polling: The client requests updates every 2 seconds.
- SSE: The server sends updates to the client.

### How to Run the Application

1. Open a terminal in the main repository folder.
2. Run the following commands:

cd Q4_CampusEats
python -m uvicorn main:app --port 8001

3. Open the following URL:

http://127.0.0.1:8001/docs

### How to Run Polling Tests

Open another terminal in the Q4_CampusEats folder
and run:

python -m locust -f locustfile.py --web-host 127.0.0.1 PollingUser

### How to Run SSE Tests

Stop the previous Locust process using Ctrl+C.

Run the following command:

python -m locust -f locustfile.py --web-host 127.0.0.1 SSEUser

### Load Test Settings

Open http://127.0.0.1:8089 in the browser.

- Host: http://127.0.0.1:8001
- Number of users: 50, 100 and 200
- Spawn rate: 10
- Run time: 60s

Test each user count separately for both variants.
Record the requests, p95 response time, staleness
and failures.

## Results

The load testing screenshots, comparison tables,
limitations and conclusions are included in the
assignment document.

## AI Tool Used

ChatGPT was used for code generation, debugging
and load testing assistance.
