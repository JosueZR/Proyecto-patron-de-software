from .cita_base import CitaBase

class Control(CitaBase):
    def __init__(self, paciente: str, fecha: str, doctor: str = "Médico de Control"):
        super().__init__(paciente, fecha, doctor)

    def tipo(self) -> str:
        return "control"

