from .cita_base import CitaBase

class ConsultaGeneral(CitaBase):
    def __init__(self, paciente: str, fecha: str, doctor: str = "Médico General"):
        super().__init__(paciente, fecha, doctor)

    def tipo(self) -> str:
        return "general"
