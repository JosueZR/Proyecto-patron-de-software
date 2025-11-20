from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, evento: str, datos: dict):
        pass

class NotificadorConsole(Observer):
    def update(self, evento: str, datos: dict):
        # Simulación de notificación (console)
        print(f"[Notificador] Evento: {evento}. Detalles: {datos.get('mensaje', '')}")

class CalendarioObserver(Observer):
    def update(self, evento: str, datos: dict):
        # Simulación de actualización de calendario
        if evento == "cita_creada":
            print(f"[Calendario] Nueva cita: {datos.get('cita_id')} - {datos.get('paciente')} - {datos.get('fecha')}")
        elif evento == "cita_cancelada":
            print(f"[Calendario] Se canceló la cita: {datos.get('cita_id')}")
