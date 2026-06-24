def crear_tarea(lista_tareas):
    titulo = input("Introduce el nombre de la nueva tarea: ").strip()
    if titulo:
        tarea = {"id": len(lista_tareas) + 1, "titulo": titulo, "completada": False}
        lista_tareas.append(tarea)
        print(f"✅ Tarea '{titulo}' añadida con éxito.")
    else:
        print("❌ El título no puede estar vacío.")
    return lista_tareas

def listar_tareas(lista_tareas):
    if not lista_tareas:
        print("\n📭 No hay tareas registradas en el equipo.")
        return
    print("\n📋 === LISTA DE TAREAS DEL EQUIPO ===")
    for t in lista_tareas:
        estado = "✅ Completada" if t["completada"] else "⏳ Pendiente"
        print(f"[{t['id']}] {t['titulo']} - {estado}")

def completar_tarea(lista_tareas):
    listar_tareas(lista_tareas)
    if not lista_tareas:
        return
    try:
        id_tarea = int(input("Introduce el ID de la tarea a completar: "))
        for t in lista_tareas:
            if t["id"] == id_tarea:
                t["completada"] = True
                print(f"🏅 ¡Felicidades! Se marcó como completada: {t['titulo']}")
                return
        print("❌ No se encontró ninguna tarea con ese ID.")
    except ValueError:
        print("❌ Por favor, introduce un número válido.")
