from pydantic import BaseModel
from typing import Dict, Optional

class MachineData(BaseModel):
    """
    Contrato de dados. Se o Node-RED enviar algo fora deste padrão, 
    o Pydantic rejeita automaticamente antes de sujar o banco.
    """
    maquina: str
    timestamp: Optional[str] = None
    leituras: Dict[str, float]