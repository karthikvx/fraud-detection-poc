import pickle

def cache_result(redis_client, key, value, expire=None):
    """Cache a result in Redis."""
    redis_client.setex(key, expire, pickle.dumps(value))

def get_cached_result(redis_client, key):
    """Retrieve a cached result from Redis."""
    cached_value = redis_client.get(key)
    if cached_value:
        return pickle.loads(cached_value)
    return None
