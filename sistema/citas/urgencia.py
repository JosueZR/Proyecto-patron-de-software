from .cita_base import CitaBase

class Urgencia(CitaBase):
    def __init__(self, paciente: str, fecha: str, doctor: str = "Urgencias"):
        super().__init__(paciente, fecha, doctor)

    def tipo(self) -> str:
        return "urgencia"
