#fecha:25-6-26
#autor:piero garcia
#tema: multiplo 7
#Escriba la función que determina si un número pasado como parámetro es múltiplo de 7

def multiplos_de_un_numero(num):
    if num % 7 ==0:
        return True
    else:
        return False
    
 # Llamadas a la función 
print("¿El 49 es múltiplo de 7?:", multiplos_de_un_numero(14))
print("¿El 10 es múltiplo de 7?:", multiplos_de_un_numero(10))