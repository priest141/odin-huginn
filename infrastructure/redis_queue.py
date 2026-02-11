import json
import redis
from typing import Dict, Any
from domain.interfaces import QueuePort

class RedisQueueAdapter(QueuePort):
    def __init__(self, redis_url: str, queue_name: str):
        self._r = redis.from_url(redis_url)
        self._queue_name = queue_name

    def push(self, data: Dict[str, Any]) -> None:
        self._r.lpush(self._queue_name, json.dumps(data))
