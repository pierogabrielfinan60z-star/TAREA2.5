#fecha:24-6-26
#autor:piero garcia
#tema: paso de parammetros por valores
#en el paso de los parametros por valor , se pasa una copia del valor de la variable a la funcion , 
# por lo que si se modifica el valor de la variable dentro de la funcion ,
# no se modifica el valor de la variable fuera de la funcion
#incrementa el valor de x en 1 , pero dentro de la funcion 
def incrementar(x):
   x +=1
   print("el valor de x dentro de la funcion es: ", x)
   
x = 5
x = incrementar(x)
#imprimira 5 o 6?
print("el valor de x fuera de la funcion es: ", x)

