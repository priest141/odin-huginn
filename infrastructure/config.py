import os

class Settings:
    @property
    def redis_url(self) -> str:
        return os.getenv("REDIS_URL", "redis://localhost:6379")

    @property
    def queue_name(self) -> str:
        return "raw_alerts_queue"

    @property
    def patrol_interval(self) -> int:
        return 300

settings = Settings()
