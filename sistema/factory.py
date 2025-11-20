from sistema.citas.consulta_general import ConsultaGeneral
from sistema.citas.urgencia import Urgencia
from sistema.citas.especialidad import Especialidad
from sistema.citas.control import Control

class CitaFactory:

    @staticmethod
    def crear(tipo: str, paciente: str, fecha: str, doctor: str = None):
        t = tipo.lower()
        if t == "general":
            return ConsultaGeneral(paciente, fecha, doctor or "Médico General")
        elif t == "urgencia":
            return Urgencia(paciente, fecha, doctor or "Urgencias")
        elif t == "especialidad":
            return Especialidad(paciente, fecha, doctor or "Especialista")
        elif t == "control":
            return Control(paciente, fecha, doctor or "Médico de Control")
        else:
            raise ValueError(f"Tipo de cita inválido: {tipo}")
