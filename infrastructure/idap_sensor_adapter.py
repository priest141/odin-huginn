import requests
from loguru import logger
from datetime import datetime
from typing import List, Dict, Any
from domain.interfaces import SensorPort

class IDAPSensorAdapter(SensorPort):
    def __init__(self):
        self.api_url = "https://idapapi.mdr.gov.br/api/mapas/listar"
        
        # Rotacionar User-Agent é sempre bom, mesmo em APIs abertas
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "application/json"
        }
        
        # Filtros de Inteligência: Estado alvo e Municípios Críticos
        self.target_uf = "SP"
        self.target_zones = ["Rio Claro", "Leme", "São Paulo"]

    def fetch_critical_alerts(self) -> List[Dict[str, Any]]:
        logger.info("📡 Iniciando interceptação no IDAP (Defesa Civil Nacional)...")
        
        try:
            response = requests.get(self.api_url, headers=self.headers, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # 1. Isolar apenas o bloco do Estado de São Paulo
            sp_data = next((estado for estado in data if estado.get("uf") == self.target_uf), None)
            
            if not sp_data or "eventoList" not in sp_data:
                logger.info("Nenhum evento ativo para o Estado de SP no momento.")
                return []

            relevant_alerts = []
            
            # 2. Varrer os eventos de SP buscando nossas zonas alvo
            for event in sp_data["eventoList"]:
                area = str(event.get("area", "")).upper()
                
                # Se a área for o Estado inteiro ("SÃO PAULO/SP") ou uma das nossas cidades
                if "SÃO PAULO/SP" in area or any(zone.upper() in area for zone in self.target_zones):
                    parsed_alert = self._parse_event(event)
                    relevant_alerts.append(parsed_alert)

            return relevant_alerts

        except requests.exceptions.RequestException as e:
            logger.error(f"Falha ao conectar com o IDAP: {e}")
            return []

    def _parse_event(self, event):
        # Converte o timestamp de milissegundos (Epoch) para legível
        data_envio_ms = event.get("dataEnvio")
        if data_envio_ms:
            dt_envio = datetime.fromtimestamp(data_envio_ms / 1000.0).isoformat()
        else:
            dt_envio = datetime.now().isoformat()

        return {
            "id_alerta": event.get("id"),
            "timestamp": dt_envio,
            "source": "IDAP_DefesaCivil",
            "categoria": event.get("categoriaEvento"),
            "severidade": event.get("severidadeStr"), # Ex: Alta, Muito alta
            "area_afetada": event.get("area"),
            "mensagem_tática": event.get("descricaoSms"),
            "status": event.get("status")
        }