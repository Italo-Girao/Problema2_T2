def suma_recursiva(lista, PI, PF):

    if PI > PF:
        return 0
    

    return lista[PI - 1] + suma_recursiva(lista, PI + 1, PF)

lista = list(map(int, input("Ingrese los números separados por espacios: ").split()))

PI = int(input("Ingrese la posición inicial: "))
PF = int(input("Ingrese la posición final: "))

resultado = suma_recursiva(lista, PI, PF)
print("La suma es:", resultado)