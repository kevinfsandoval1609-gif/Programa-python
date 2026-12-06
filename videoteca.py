catalogo = [
    ["Civil War", 2016, 8, "Acción"],
    ["Fast & Furious", 2001, 7, "Acción"],
    ["John Wick", 2014, 9, "Acción"],
    ["Matrix", 1999, 9, "Ciencia ficción"],
    ["El Conjuro", 2013, 7, "Terror"],
    ["Deadpool", 2016, 8, "Comedia"],
    ["X-Men", 2000, 6, "Ciencia ficción"],
]
def contar_titulos(matriz, umbral_calificacion, anio_limite):
    contador = 0
    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
    return contador
umbral = 8
anio_minimo = 2015

total = contar_titulos(catalogo, umbral, anio_minimo)
print("Total de títulos que cumplen ambos criterios:", total)
