from datetime import datetime

class OrdenarPorFecha:
    def ordenar(self, lista_citas: list) -> list:
        def key_fn(c):
            f = c.get("fecha")
            # aceptar 'YYYY-MM-DD HH:MM' o ISO
            try:
                return datetime.fromisoformat(f)
            except Exception:
                from datetime import datetime as dt
                return dt.strptime(f, "%Y-%m-%d %H:%M")
        return sorted(lista_citas, key=key_fn)

class OrdenarPorPaciente:
    def ordenar(self, lista_citas: list) -> list:
        return sorted(lista_citas, key=lambda c: (c.get("paciente","").lower(), c.get("fecha")))

class OrdenarPorTipo:
    prioridad = {"urgencia": 0, "especialidad": 1, "general": 2, "control": 3}
    def ordenar(self, lista_citas: list) -> list:
        return sorted(lista_citas, key=lambda c: self.prioridad.get(c.get("tipo"), 99))
