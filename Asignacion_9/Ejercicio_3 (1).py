import os

#Iterativa
def Lista_Iterativa(Ruta):
    #Usamos una pila pra guardar las rutas pendientes
    Pila = [Ruta]
    while Pila:
        #Sacamos la ultima ruta
        Actual = Pila.pop()
        print(Actual)
        #En casode ser carpeta se le agrega su contenido
        if os.path.isdir(Actual):
            for item in os.listdir(Actual):
                Pila.append(os.path.join(Actual, item))

#Recursiva
def Lista_Recursiva(Ruta, Nivel = 0):
    #Imprime el nombre del archivo o carpeta
    print(" "* Nivel + f"- {os.path.basename(Ruta)}")
    #caso base - se termina cuando no es carpeta
    if not os.path.isdir(Ruta):
        return
    #Caso recursivo - se recorre la carpeta
    for item in os.listdir(Ruta):
        Lista_Recursiva(os.path.join(Ruta, item), Nivel + 1)