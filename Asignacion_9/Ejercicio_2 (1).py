#Iterativo
def Contar_Iterativo(Arreglo, x):
    #Hacemos el contador con valor 0
    Contador = 0
    for Elemento in Arreglo:
        if Elemento == x:
            Contador +=1
    return Contador

print("Contar Iterativo: ", Contar_Iterativo([1, 2, 3, 4, 5, 6], 7))

#Recursivo
def Contar_Recursivo(Arreglo, x, i = 0):
    # Caso base: Si el indice esta fuera del rango (llego al final),
    # ya no hay nada que contar, retorna 0 [cite: 25]
    if i == len(Arreglo):
        return 0
    
    # Caso recursivo: Suma 1 si el elemento actual es x (o 0 si no lo es)
    # y anade el resultado de la llamada recursiva con el siguiente indice [cite: 25]
    return(1 if Arreglo[i] == x else 0) + Contar_Recursivo(Arreglo, x, i + 1)

print("Contar Recursivo: ", Contar_Recursivo([1, 2, 3, 4, 5, 6], 7))
print("Contar Recursivo (Prueba): ", Contar_Recursivo([2, 4, 2, 8, 2, 3], 2))