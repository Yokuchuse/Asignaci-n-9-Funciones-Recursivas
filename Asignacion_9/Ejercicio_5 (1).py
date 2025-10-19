#Iterativa
def Palindromo_Iterativa(Numero):
    
    Numero_str = str(Numero)
    return Numero_str == Numero_str[::-1]
print("Palindromo Iterativa: ", Palindromo_Iterativa(123456))

#Recursiva
def Palindromo_Recursivo(Numero_str):
    # Caso base (Exito): Si la cadena tiene 0 o 1 caracter, es palindromo [cite: 37, 38]
    if len (Numero_str) <= 1:
        return True
    
    # Caso base (Fallo): Si los extremos son diferentes, no es palindromo
    if Numero_str[0] != Numero_str[-1]:
        return False
        
    # Caso recursivo: Compara la subcadena interna (recorta los extremos) [cite: 38]
    return Palindromo_Recursivo(Numero_str[1:-1])

print("Palindromo Recursiva: ", Palindromo_Recursivo(str(123456)))
print("Palindromo Recursiva (Prueba): ", Palindromo_Recursivo(str(12321)))