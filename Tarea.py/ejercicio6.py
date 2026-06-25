#fecha:25-6-26
#autor:piero garcia
#tema: Elevacion de exponentes 
#Diseñe la función que determina la cantidad de cifras que tiene un número entero - este entero pasa como parámetro. Por ejemplo:

#si el número es 12 tiene 2 cifras

#si el número es 157 tiene 3 cifras

#si el número es 999 tiene 3 cifras

#si el número es 15000 tiene 5 cifras. 

#si el número es -145 tiene 3 cifras

#Debe usar un bucle while
def contar_cifras(numero):
    numero = abs(numero)
    if numero == 0:
        return 1
        
    contador = 0
    while numero > 0:
        numero = numero // 10  
        contador = contador + 1
        
    return contador

#Llamadas a la función 
print("Cifras de 12:", contar_cifras(12))        
print("Cifras de 999:", contar_cifras(999))      
print("Cifras de 15000:", contar_cifras(15000)) 
print("Cifras de -145:", contar_cifras(-145))  