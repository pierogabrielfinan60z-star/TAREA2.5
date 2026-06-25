#fecha:25-6-26
#autor:piero garcia
#tema: temperatura
#La temperatura en Celsius (°C) se puede convertir a Fahrenheit (°F) con esta fórmula: °F = (°C x 9/5) + 32. Escribe una función que permita convertir la temperatura Celsius en Fahrenheit.


def celsius_a_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

#llamada
print("0°C equivalen a:", celsius_a_fahrenheit(0), "°F")
print("100°C equivalen a:", celsius_a_fahrenheit(100), "°F")
print("25°C equivalen a:", celsius_a_fahrenheit(25), "°F")