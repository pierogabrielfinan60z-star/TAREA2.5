#fecha:25-6-26
#autor:piero garcia
#tema: retorno de valores en las funciones

#Escriba la función que recibe como parámetro 3 números reales(float)  y devuelve el promedio de estos números.
def calcular_promedio(num1, num2, num3):
    promedio = float(num1) + float(num2) + float(num3) /3
    return promedio

#Llamando a la funcion calcular_promedio
print("El promedio es:" , calcular_promedio(10.9, 7.2 , 8.1))
print("El promedio es:", calcular_promedio(9.3, 3.2, 5.4))
