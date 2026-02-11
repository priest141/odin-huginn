from loguru import logger
from domain.interfaces import SensorPort, QueuePort

class ScoutUseCase:
    def __init__(self, sensor: SensorPort, queue: QueuePort):
        self._sensor = sensor
        self._queue = queue

    def execute(self) -> None:
        logger.info("🦅 Huginn iniciando patrulha no IDAP...")
        alerts = self._sensor.fetch_critical_alerts()
        
        for alert in alerts:
            self._queue.push(alert)
            logger.info(f"Dados do alerta {alert.get('id_alerta')} enviados para o Odin Core.")
