from .cita_base import CitaBase

class Especialidad(CitaBase):
    def __init__(self, paciente: str, fecha: str, doctor: str = "Especialista"):
        super().__init__(paciente, fecha, doctor)

    def tipo(self) -> str:
        return "especialidad"
