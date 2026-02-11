from abc import ABC, abstractmethod
from typing import List, Dict, Any

class SensorPort(ABC):
    @abstractmethod
    def fetch_critical_alerts(self) -> List[Dict[str, Any]]:
        """Fetches critical alerts from the sensor source."""
        pass

class QueuePort(ABC):
    @abstractmethod
    def push(self, data: Dict[str, Any]) -> None:
        """Pushes data to the queue."""
        pass
