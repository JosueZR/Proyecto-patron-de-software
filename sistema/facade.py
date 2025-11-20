from sistema.database import Database
from sistema.factory import CitaFactory
from sistema.observer import NotificadorConsole, CalendarioObserver
from typing import Optional
import copy

class SistemaConsultorio:
    def __init__(self):
        self.db = Database()
        # observers registrables
        self._observers = [NotificadorConsole(), CalendarioObserver()]

    # Observers
    def agregar_observer(self, observer):
        self._observers.append(observer)

    def quitar_observer(self, observer):
        self._observers.remove(observer)

    def _notificar(self, evento: str, datos: dict):
        for obs in list(self._observers):  # lista copia por seguridad
            try:
                obs.update(evento, datos)
            except Exception as e:
                print(f"[Error notificador] {e}")

    # Operaciones principales
    def agendar_cita(self, tipo: str, paciente: str, fecha: str, doctor: Optional[str] = None) -> dict:
        cita_obj = CitaFactory.crear(tipo, paciente, fecha, doctor)
        citas = self.db.read()
        citas.append(cita_obj.to_dict())
        self.db.write(citas)
        self._notificar("cita_creada", {
            "cita_id": cita_obj.id,
            "paciente": paciente,
            "fecha": fecha,
            "mensaje": f"Cita creada para {paciente} el {fecha}"
        })
        return cita_obj.to_dict()

    def cancelar_cita(self, cita_id: str) -> bool:
        citas = self.db.read()
        nueva = [c for c in citas if c.get("id") != cita_id]
        if len(nueva) == len(citas):
            return False  # no encontrada
        self.db.write(nueva)
        self._notificar("cita_cancelada", {
            "cita_id": cita_id,
            "mensaje": f"Cita {cita_id} cancelada"
        })
        return True

    def listar_citas(self, strategy=None) -> list:
        citas = self.db.read()
        if strategy is not None:
            try:
                citas = strategy.ordenar(copy.deepcopy(citas))
            except Exception as e:
                print(f"[Error strategy] {e}")
        return citas

    def obtener_cita(self, cita_id: str) -> Optional[dict]:
        citas = self.db.read()
        for c in citas:
            if c.get("id") == cita_id:
                return c
        return None

    def actualizar_cita(self, cita_id: str, **kwargs) -> Optional[dict]:
        citas = self.db.read()
        updated = False
        for c in citas:
            if c.get("id") == cita_id:
                for k, v in kwargs.items():
                    if k in c:
                        c[k] = v
                updated = True
                break
        if updated:
            self.db.write(citas)
            self._notificar("cita_actualizada", {
                "cita_id": cita_id,
                "mensaje": f"Cita {cita_id} actualizada"
            })
            return c
        return None
