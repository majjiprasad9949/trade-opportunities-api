import time
from collections import defaultdict

requests_log = defaultdict(list)

RATE_LIMIT = 5
WINDOW = 60

def check_rate_limit(user_id: str):
    now = time.time()
    window_start = now - WINDOW

    requests = requests_log[user_id]
    requests_log[user_id] = [r for r in requests if r > window_start]

    if len(requests_log[user_id]) >= RATE_LIMIT:
        return False

    requests_log[user_id].append(now)
    return True