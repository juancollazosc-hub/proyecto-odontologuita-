import json
import os

ARCHIVO = "clinica.json"
DEFAULT_ODONTOLOGOS = ["Cesar Ortega", "David Carbajal", "Riascos Paz"]

def cargar_datos():

    if not os.path.exists(ARCHIVO):
        datos = {
            "pacientes": [],
            "citas": [],
            "tratamientos": [],
            "odontologos": DEFAULT_ODONTOLOGOS.copy()
        }
        guardar_datos(datos)
        return datos

    with open(ARCHIVO, "r", encoding="utf-8") as f:
        datos = json.load(f)

    
    if "pacientes" not in datos:
        datos["pacientes"] = []
    if "citas" not in datos:
        datos["citas"] = []
    if "tratamientos" not in datos:
        datos["tratamientos"] = []
    if "odontologos" not in datos or not isinstance(datos["odontologos"], list):
        datos["odontologos"] = DEFAULT_ODONTOLOGOS.copy()

    return datos

def guardar_datos(datos):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)
