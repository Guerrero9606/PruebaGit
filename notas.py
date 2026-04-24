estudiantes = [
    {'nombre': 'Juan', 'notas':[3.0, 4.0, 3.8]},
    {'nombre': 'Ana', 'notas':[5.0, 4.0, 4.8]},
    {'nombre': 'Andres', 'notas':[3.5, 3.5, 4.8]}
]

print("---BASE DE DATOS CARGADA---")
print(f"Total de estudiantes: {len(estudiantes)}")

def generar_reporte(estudiantes):
    print("\n--- REPORTE FINAL ---\n")
    for est in estudiantes:
        suma = sum(est['notas'])
        prom = suma / len(est['notas'])

        estado = "Aprobado" if prom >= 3.0 else "Reprobado"
        print(f"Estudiante: {est['nombre']} | Estado: {estado}")

generar_reporte(estudiantes)