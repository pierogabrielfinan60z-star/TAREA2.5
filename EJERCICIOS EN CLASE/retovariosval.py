#fecha:24-6-26
#autor:piero garcia
#tema: funcion que retorna varios valores.

#La funcion retorna 2 valores : la suma y el producto de 2 numeros
def operaciones(num1,num2):
    suma = num1 + num2
    producto = num1 * num2
    return suma, producto
#llamada 
a=15
b=20
suma, prod = operaciones(a,b)
print("la suma de %d y %d es %d " %(a,b,suma))
print("el producto de %d y %d es %d " %(a,b,prod))
