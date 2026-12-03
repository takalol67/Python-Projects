numeros = [14, 7, 22, 9, 30, 11, 18, 5, 26, 13]
contador=0
suma=0
menor = numeros[0]
promedio=0
contador_promedio=0
suma_impar=0
for numero in numeros:

    if numero > 15:
        contador+=1
    if numero % 2 == 0:
        suma+=numero
    if numero % 2 == 1:
            contador_promedio+=1
            suma_impar+=numero
    if numero < menor:
        menor=numero
print(f"Hay {contador} numeros mayores a 15")
print(suma)
print(menor)
promedio=suma_impar/contador_promedio
print(promedio)