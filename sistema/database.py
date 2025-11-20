import json
import os
from threading import Lock

class Database:
    _instance = None
    _lock = Lock()
    FILE = os.path.join("data", "citas.json")

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # crea carpeta data y archivo si no existen
        data_dir = os.path.dirname(self.FILE)
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)
        if not os.path.exists(self.FILE):
            with open(self.FILE, "w", encoding="utf-8") as f:
                json.dump([], f, indent=4)

    def read(self):
        with open(self.FILE, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []

    def write(self, datos):
        with open(self.FILE, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
