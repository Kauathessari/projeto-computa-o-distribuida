import json

from app.db.redis import redis_client


def get_json(key: str) -> dict | list | None:
    value = redis_client.get(key)
    if not value:
        return None
    return json.loads(value)


def set_json(key: str, value: dict | list, ttl_seconds: int = 30) -> None:
    redis_client.setex(key, ttl_seconds, json.dumps(value, default=str))


def delete_pattern(pattern: str) -> None:
    for key in redis_client.scan_iter(pattern):
        redis_client.delete(key)
