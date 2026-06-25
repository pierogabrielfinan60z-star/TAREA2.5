#fecha:24-6-26
#autor:piero garcia
#tema: retorno de valores en las funciones

#definicion de la funcion
def cuadrado(num):
    total=num*num #tambien : num**2
    return total

#def cuadrado(num):
    return num*num #tambien: num**2
def saludos(nombre):
    cad =f"""hola {nombre}, bienvenido a la pucese
    """
    return cad
#funcion que clacula el area de la circunferencia
def area_circunferencia(radio):
    area = 3.1416 * radio**2
    return area

#llamada a la funcion
x= cuadrado(10)
x= x + 10
print (f"resultado de 10*10 + 10 = {x}")
print("el cuadrado de 11 es ", cuadrado(11))
print("el cuadrado de 9 es ", cuadrado(9))
print(saludos("ana"))
print(saludos("angel"))
print(saludos ("Juan perez"))

resultado = area_circunferencia(10)
print(f"el area de la circunferencia de radio 10 es {resultado}")
print(f"el area de la circunferencia de radio 5 es {area_circunferencia(5)}")

#es correcta esta llamada? #si es correcta , cual es el resultado?
#R: si es correcta . resultado = 81
total = cuadrado(cuadrado(3))
print(total)

#es correcta esta llamada? #si es correcta , cual es el resultado?
#R: si es correcta . resultado = 31416.0
total = area_circunferencia(cuadrado(10))
print(total)

#es correcta esta llamada? #si es correcta , cual es el resultado?
#R: si es correcta . resultado = 530.9304
total = area_circunferencia(45/9 + 8)
print(total)

#es correcta esta llamada? #si es correcta , cual es el resultado?
#R: si es correcta . resultado = 256

total= cuadrado(cuadrado(cuadrado(2)))
print(total)