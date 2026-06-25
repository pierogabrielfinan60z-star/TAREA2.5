#fecha:25-6-26
#autor:piero garcia
#tema: parametro
#Una función recibe 2 enteros como parámetros, el primero es el número base, mientras que el segundo indica el exponente al que se va elevar el número base. Por ejemplo, si el primer número es 2 y el segundo número es 5, el proceso a realizar sería 2 x 2 x 2 x 2 x 2 = 32 (en otras palabras 2 elevado a la quinta potencia).

def elevar_potencia(base, exponente):
    resultado = base ** exponente
    return resultado
#  Llamadas a la función
print("2 elevado a la 5 es:", elevar_potencia(2, 5))
print("3 elevado a la 4 es:", elevar_potencia(3, 4))