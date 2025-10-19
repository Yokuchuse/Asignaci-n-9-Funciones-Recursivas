#Iterativa
def Invertir_Iterativa(Cadena):
    Invertida = ""
    #Se recorren los caracteres y los agregamos al inicio de la nueva cadena
    for c in Cadena:
        Invertida = c + Invertida
    return Invertida

print("Invertir Iterativa: ", Invertir_Iterativa("Hola"))

#Recursiva
def Invertir_Recursiva(Cadena):
    #Caso base - en caso de que tenga 0 o 1 ya estara invertida 
    if len(Cadena) <= 1:
        return Cadena
    #Caso Recursivo - Con el ultimo caracter lo concatanamos con la inversion de los demas
    return Cadena[-1] + Invertir_Recursiva(Cadena[:-1])

print("Invertir Recursiva: ", Invertir_Recursiva("Hola"))