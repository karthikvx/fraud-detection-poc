from src.utils.caching import cache_result, get_cached_result
from redis import Redis
import pickle

def test_caching():
    redis_client = Redis(host='redis', port=6379, db=0)
    key = "test:cache:key"
    value = True

    # Cache a result
    cache_result(redis_client, key, value, expire=10)

    # Retrieve the cached result
    cached_value = get_cached_result(redis_client, key)
    assert cached_value == value

    # Clean up
    redis_client.delete(key)

def test_caching_expired():
    redis_client = Redis(host='redis', port=6379, db=0)
    key = "test:cache:expired"
    value = False

    # Cache a result with short expiration
    cache_result(redis_client, key, value, expire=1)

    # Wait for expiration
    import time
    time.sleep(1.1)

    # Retrieve the cached result (should be None)
    cached_value = get_cached_result(redis_client, key)
    assert cached_value is None

    # Clean up
    redis_client.delete(key)
