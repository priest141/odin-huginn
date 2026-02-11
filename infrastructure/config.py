import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    @property
    def redis_url(self) -> str:
        return os.getenv("REDIS_URL")

    @property
    def queue_name(self) -> str:
        return os.getenv("QUEUE_NAME", "raw_alerts_queue")

    @property
    def patrol_interval(self) -> int:
        return int(os.getenv("PATROL_INTERVAL", "300"))

    @property
    def idap_api_url(self) -> str:
        return os.getenv("IDAP_API_URL")

settings = Settings()
