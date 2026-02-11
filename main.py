import time
from loguru import logger
from infrastructure.config import settings
from infrastructure.redis_queue import RedisQueueAdapter
from infrastructure.idap_sensor_adapter import IDAPSensorAdapter
from application.scout_use_case import ScoutUseCase

def main():
    logger.info("🦅 Huginn: Preparando para decolagem...")

    # Dependency Injection
    try:
        queue_adapter = RedisQueueAdapter(settings.redis_url, settings.queue_name)
        sensor_adapter = IDAPSensorAdapter()
        scout = ScoutUseCase(sensor_adapter, queue_adapter)
        
        logger.info("🦅 Huginn: Voando!")

        while True:
            scout.execute()
            time.sleep(settings.patrol_interval)
            
    except Exception as e:
        logger.error(f"🦅 Huginn caiu! Erro: {e}")
        raise

if __name__ == "__main__":
    main()
