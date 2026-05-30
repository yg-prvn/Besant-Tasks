import time

device_requests = {}

MAX_REQUESTS = 3
WINDOW_SECONDS = 10


def is_rate_limited(device_id):
    current_time = time.time()

    if device_id not in device_requests:
        device_requests[device_id] = []

    # Keep only requests within the window
    device_requests[device_id] = [
        ts for ts in device_requests[device_id]
        if current_time - ts < WINDOW_SECONDS
    ]

    if len(device_requests[device_id]) >= MAX_REQUESTS:
        return True

    device_requests[device_id].append(current_time)

    return False