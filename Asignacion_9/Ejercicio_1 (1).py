#Iterativa
def Suma_Iterativa(Arreglo):
    #Variable de suma con valor de 0
    Suma = 0
    for Numero in Arreglo:
        #Hacemos que en cada iteractiva se le sume el numero actual
        Suma += Numero
    #La suma total
    return Suma

print("Suma interativa: ", Suma_Iterativa([1, 2, 3, 4]))

#Recusiva
def Suma_Recursiva(Arreglo):
    # Caso base: Si el arreglo esta vacio, la suma es 0 [cite: 17]
    if len(Arreglo) == 0:
        return 0
    # Caso recursivo: Suma el primer elemento con el resultado
    # de la suma del resto del arreglo [cite: 17]
    return Arreglo[0] + Suma_Recursiva(Arreglo[1:])

print("Suma Recursiva: ", Suma_Recursiva([1, 2, 3, 4]))