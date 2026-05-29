import matplotlib.pyplot as plt

# 1. Variables para acumular los datos
ventas_totales = 0
cantidades_por_producto = {}
ventas_por_mes = {}

# 2. Leer el archivo CSV línea por línea
with open('datos/ventas.csv', 'r') as archivo:
    lineas = archivo.readlines()
    
    # Nos saltamos la primera línea (producto,cantidad,precio,fecha) porque son los títulos
    for linea in lineas[1:]:
        # Limpiamos los saltos de línea y separamos por comas
        datos = linea.strip().split(',')
        
        producto = datos[0]
        cantidad = int(datos[1])
        precio = int(datos[2])
        fecha = datos[3] # Formato: YYYY-MM-DD
        mes = fecha[:7]  # Nos quedamos con los primeros 7 caracteres (Ej: "2026-01")
        
        # OBJETIVO 1: Calcular ventas totales (cantidad * precio)
        total_fila = cantidad * precio
        ventas_totales += total_fila
        
        # OBJETIVO 2: Contar cantidades para saber cuál es el más vendido
        if producto in cantidades_por_producto:
            cantidades_por_producto[producto] += cantidad
        else:
            cantidades_por_producto[producto] = cantidad
            
        # OBJETIVO 3: Agrupar ventas por mes
        if mes in ventas_por_mes:
            ventas_por_mes[mes] += total_fila
        else:
            ventas_por_mes[mes] = total_fila

# Identificar el producto más vendido buscando el mayor en el diccionario
producto_mas_vendido = max(cantidades_por_producto, key=cantidades_por_producto.get)

# 3. Mostrar los resultados en la consola
print("--- RESUMEN DE INDICADORES (PYTHON PURO) ---")
print(f"Ventas Totales: ${ventas_totales}")
print(f"Producto más vendido: {producto_mas_vendido}")
print("\nVentas por Mes:")
for m, v in sorted(ventas_por_mes.items()):
    print(f"Mes {m}: ${v}")

# 4. Graficar la evolución temporal (Ordenando los meses)
meses_ordenados = sorted(ventas_por_mes.keys())
valores_ordenados = [ventas_por_mes[m] for m in meses_ordenados]

plt.figure(figsize=(8, 4))
plt.plot(meses_ordenados, valores_ordenados, marker='o', color='g')
plt.title('Evolución Temporal de Ventas - Escenario B')
plt.xlabel('Mes')
plt.ylabel('Ventas Totales ($)')
plt.grid(True)

# Guardado obligatorio
plt.savefig('resultados/evolucion_ventas.png')
print("\n[OK] Gráfico guardado en 'resultados/evolucion_ventas.png'")
