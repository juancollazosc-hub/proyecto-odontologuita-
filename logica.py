from datos import cargar_datos, guardar_datos
from datetime import datetime, timedelta


DURACION_TOTAL = timedelta(hours=3)
DT_FORMAT = "%Y-%m-%d %H:%M"  

# ---------------- PACIENTES ----------------
def agregar_paciente(nombre, edad, identificacion, telefono):
    datos = cargar_datos()
    pacientes = datos["pacientes"]


    identificacion = str(identificacion).strip()
    telefono = str(telefono).strip()


    for p in pacientes:
        if str(p.get("identificacion")) == identificacion:
            return False, " La identificación ya está registrada."
        if str(p.get("telefono")) == telefono:
            return False, " El número telefónico ya está registrado."

    nuevo = {
        "id": len(pacientes) + 1,
        "nombre": nombre.strip(),
        "edad": int(edad),
        "identificacion": identificacion,
        "telefono": telefono
    }

    pacientes.append(nuevo)
    guardar_datos(datos)
    return True, f"✔ Paciente registrado (ID {nuevo['id']})."

def listar_pacientes():
    return cargar_datos()["pacientes"]

def get_paciente_por_id(id_paciente):
    datos = cargar_datos()
    for p in datos["pacientes"]:
        if p["id"] == id_paciente:
            return p
    return None

def eliminar_paciente(id_paciente):
    datos = cargar_datos()
    datos["pacientes"] = [p for p in datos["pacientes"] if p["id"] != id_paciente]

    datos["citas"] = [c for c in datos["citas"] if c["id_paciente"] != id_paciente]
    guardar_datos(datos)

# ---------------- CITAS ----------------
def doctor_ocupado(fecha, hora, doctor):
    """
    Verifica si el doctor ya tiene una cita que choque con la nueva (fecha+hora).
    """
    datos = cargar_datos()
    try:
        inicio_nuevo = datetime.strptime(f"{fecha} {hora}", "%Y-%m-%d %H:%M")
    except Exception:

        return True, "Formato de fecha/hora inválido."

    fin_nuevo = inicio_nuevo + DURACION_TOTAL

    for c in datos["citas"]:
        if c.get("odontologo") != doctor:
            continue
        try:
            inicio_exist = datetime.strptime(f"{c['fecha']} {c['hora']}", "%Y-%m-%d %H:%M")
            fin_exist = datetime.strptime(c["salida"], DT_FORMAT)
        except Exception:
            # ignorar citas mal formateadas
            continue

        # Si hay intersección de intervalos => ocupado
        if (inicio_nuevo < fin_exist) and (fin_nuevo > inicio_exist):
            return True, f"Choque con cita ID {c['id']} (desde {inicio_exist.strftime(DT_FORMAT)} hasta {fin_exist.strftime(DT_FORMAT)})."

    return False, ""

def crear_cita(id_paciente, fecha, hora, odontologo):
    datos = cargar_datos()

    # Validar formato fecha y hora
    try:
        inicio = datetime.strptime(f"{fecha} {hora}", "%Y-%m-%d %H:%M")
    except ValueError:
        return False, " Formato inválido. Fecha debe ser YYYY-MM-DD y hora HH:MM (24h)."

    # Validar paciente registrado
    paciente = get_paciente_por_id(id_paciente)
    if paciente is None:
        return False, " Paciente no registrado (ID inválida)."

    # Validar odontólogo válido
    if odontologo not in datos["odontologos"]:
        return False, " Odontólogo no válido. Seleccione uno de la lista."

    # Validar disponibilidad del doctor
    ocupado, msg = doctor_ocupado(fecha, hora, odontologo)
    if ocupado:
        # si doctor_ocupado devolvió mensaje útil, retornarlo
        return False, " El odontólogo no está disponible. " + (msg or "")

    salida = inicio + DURACION_TOTAL

    nueva = {
        "id": len(datos["citas"]) + 1,
        "id_paciente": id_paciente,
        "fecha": fecha,
        "hora": hora,
        "odontologo": odontologo,
        "salida": salida.strftime(DT_FORMAT)
    }

    datos["citas"].append(nueva)
    guardar_datos(datos)
    return True, f"✔ Cita creada (ID {nueva['id']}). Entrada: {inicio.strftime(DT_FORMAT)} - Salida: {salida.strftime(DT_FORMAT)}"

def listar_citas():
    return cargar_datos()["citas"]

# ---------------- TRATAMIENTOS ----------------
def registrar_tratamiento(id_paciente, tipo, costo, fecha):
    datos = cargar_datos()
    nuevo = {
        "id": len(datos["tratamientos"]) + 1,
        "id_paciente": id_paciente,
        "tipo": tipo,
        "costo": costo,
        "fecha": fecha
    }
    datos["tratamientos"].append(nuevo)
    guardar_datos(datos)

def listar_tratamientos():
    return cargar_datos()["tratamientos"]
