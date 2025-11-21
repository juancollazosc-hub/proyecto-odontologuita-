from logica import (
    agregar_paciente, listar_pacientes, eliminar_paciente,
    crear_cita, listar_citas,
    registrar_tratamiento, listar_tratamientos, get_paciente_por_id
)
from datos import cargar_datos

def input_numero(msg):
    while True:
        val = input(msg)
        if val.isdigit():
            return int(val)
        print(" Ingrese un número válido.")

def menu_pacientes():
    print("\n--- Gestión de Pacientes ---")
    print("1. Registrar paciente")
    print("2. Listar pacientes")
    print("3. Eliminar paciente")
    opc = input("Opción: ")

    if opc == "1":
        nombre = input("Nombre completo: ").strip()
        edad = input_numero("Edad: ")
        identificacion = input("Identificación: ").strip()
        telefono = input("Teléfono: ").strip()

        ok, msg = agregar_paciente(nombre, edad, identificacion, telefono)
        print(msg)

    elif opc == "2":
        pacientes = listar_pacientes()
        if not pacientes:
            print("No hay pacientes registrados.")
        for p in pacientes:
            print(p)

    elif opc == "3":
        idp = input_numero("ID del paciente a eliminar: ")
        paciente = get_paciente_por_id(idp)
        if not paciente:
            print(" No existe paciente con esa ID.")
            return
        eliminar_paciente(idp)
        print("✔ Paciente y sus citas (si las tenía) eliminados.")

def menu_citas():
    print("\n--- Sistema de Citas Odontológicas ---")
    print("1. Crear cita")
    print("2. Listar citas")
    opc = input("Opción: ")

    if opc == "1":
        idp = input_numero("ID del paciente: ")
        fecha = input("Fecha (YYYY-MM-DD): ").strip()
        hora = input("Hora (HH:MM) en 24h: ").strip()

        datos = cargar_datos()
        print("\nSeleccione Odontólogo:")
        for i, doc in enumerate(datos["odontologos"], 1):
            print(f"{i}. {doc}")

        ind = input_numero("Opción (número): ")
        if ind < 1 or ind > len(datos["odontologos"]):
            print(" Opción inválida.")
            return

        odontologo = datos["odontologos"][ind - 1]

        ok, msg = crear_cita(idp, fecha, hora, odontologo)
        print(msg)

    elif opc == "2":
        citas = listar_citas()
        if not citas:
            print("No hay citas registradas.")
        for c in citas:
            print(c)

def menu_tratamientos():
    print("\n--- Gestión de Tratamientos ---")
    print("1. Registrar tratamiento")
    print("2. Listar tratamientos")
    opc = input("Opción: ")

    if opc == "1":
        idp = input_numero("ID Paciente: ")
        tipo = input("Tipo de tratamiento: ").strip()
        costo = input_numero("Costo: ")
        fecha = input("Fecha (YYYY-MM-DD): ").strip()
        registrar_tratamiento(idp, tipo, costo, fecha)
        print("✔ Tratamiento registrado.")
    elif opc == "2":
        for t in listar_tratamientos():
            print(t)

def main():
    while True:
        print("\n========== CLÍNICA ODONTOLÓGICA ==========")
        print("1. Gestión de Pacientes")
        print("2. Gestión de Citas")
        print("3. Gestión de Tratamientos")
        print("4. Salir")

        op = input("Seleccione una opción: ").strip()

        if op == "1":
            menu_pacientes()
        elif op == "2":
            menu_citas()
        elif op == "3":
            menu_tratamientos()
        elif op == "4":
            print("Saliendo...")
            break
        else:
            print(" Opción inválida.")

if __name__ == "__main__":
    main()
