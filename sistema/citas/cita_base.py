from abc import ABC, abstractmethod
from datetime import datetime
import uuid

class CitaBase(ABC):
    def __init__(self, paciente: str, fecha: str, doctor: str = "Sin asignar"):
        """
        fecha: ISO-like string 'YYYY-MM-DD HH:MM'
        """
        self.id = str(uuid.uuid4())
        self.paciente = paciente
        self.fecha = fecha  # guardamos como string ISO 'YYYY-MM-DD HH:MM'
        self.doctor = doctor
        self.creada_en = datetime.now().isoformat()

    @abstractmethod
    def tipo(self) -> str:
        pass

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "tipo": self.tipo(),
            "paciente": self.paciente,
            "fecha": self.fecha,
            "doctor": self.doctor,
            "creada_en": self.creada_en
        }

    @staticmethod
    def fecha_a_datetime(fecha_str: str):
        # acepta 'YYYY-MM-DD HH:MM' o ISO
        try:
            return datetime.fromisoformat(fecha_str)
        except Exception:
            return datetime.strptime(fecha_str, "%Y-%m-%d %H:%M")
