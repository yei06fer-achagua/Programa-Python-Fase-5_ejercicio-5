def calcular_total_horas(horas):
    return sum(horas)

def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

# Datos de los equipos
equipo = [
    ["Ana García", 8, 9, 8, 8, 8],
    ["Luis Pérez", 7, 7, 8, 7, 7],
    ["Marta Ruiz", 9, 9, 8, 9, 9],
    ["Carlos Díaz", 8, 8, 8, 8, 8]
]

# Mostrar resultados
print("=" * 55)
print(f"{'Recurso':<15} | {'Total Horas':^12} | {'Clasificación':^18}")
print("-" * 55)

for persona in equipo:
    nombre = persona[0]
    horas_semanales = persona[1:]
    total = calcular_total_horas(horas_semanales)
    tipo_jornada = clasificar_jornada(total)
    print(f"{nombre:<15} | {total:^12} | {tipo_jornada:^18}")

print("=" * 55)