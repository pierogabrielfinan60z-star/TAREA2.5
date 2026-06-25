#fecha:25-6-26
#autor:piero garcia
#tema: retorno de valores en las funciones
#Escriba la función que recibe como parámetro 3 números reales y devuelve el promedio de estos números, y  la sumatoria de los mismos.
def calcular_promedio(n1, n2, n3):
    suma= float(n1) + float(n2) + float(n3)
    promedio= suma /3
    return suma, promedio
#Llamadas a la función
total1, prom1 = calcular_promedio(10.0, 7.5, 8.0)
print(f"resultado 1 - sumatoria:{total1}, Promedio: {prom1}")
total2, prom2 = calcular_promedio(9.0, 3.5, 5.0)
print(f"Resultado 2 -> Sumatoria: {total2}, Promedio: {prom2}")