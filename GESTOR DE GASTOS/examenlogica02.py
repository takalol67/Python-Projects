numeros = [8, 15, 3, 22, 11, 6, 19, 4, 13, 20]

contador = 0
suma = 0

mayor = numeros[1]
segundo_mayor = numeros[0]

for i in range(2, len(numeros)): #range genera una secuencia de numeros, 2 indica desde q indice comienza, len cuenta la cantidad de elementos de la lista.
    numero = numeros[i]

    if numero % 3 == 0:
        contador += 1

    if numero > 10:
        suma += numero

    if numero > mayor:
        segundo_mayor = mayor
        mayor = numero

    elif numero > segundo_mayor:
        segundo_mayor = numero

print(f"Hay {contador} números que se pueden dividir entre 3")
print(suma)
print("Número mayor:", mayor)
print("Segundo número mayor:", segundo_mayor)