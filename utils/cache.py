import time

cache = {}

def make_key(user, sector):
    return f"{user}:{sector}"

def get_cache(key):
    if key in cache:
        data, expiry = cache[key]
        if time.time() < expiry:
            return data
    return None

def set_cache(key, value, ttl=300):
    cache[key] = (value, time.time() + ttl)