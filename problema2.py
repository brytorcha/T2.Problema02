def suma_recursiva(lista, pi, pf):
    """
    Función recursiva que retorna la suma de los elementos
    entre la posición inicial PI y la posición final PF (1-indexado).
    
    Ejemplo: [2,4,6,3], PI=2, PF=3 -> 4+6 = 10
    """
    # Convertir a índices base 0
    inicio = pi - 1
    fin = pf - 1
    
    # Caso base: si inicio > fin, no hay más elementos que sumar
    if inicio > fin:
        return 0
    
    # Caso base: un solo elemento
    if inicio == fin:
        return lista[inicio]
    
    # Caso recursivo: sumar el elemento actual + recursión del resto
    return lista[inicio] + suma_recursiva(lista, pi + 1, pf)


def main():
    print("=" * 50)
    print("  SUMA RECURSIVA ENTRE POSICIONES")
    print("=" * 50)
    
    print("\nIngrese los elementos de la lista.")
    print("(Escriba los números separados por comas)")
    
    while True:
        try:
            entrada = input("Lista: ")
            lista = [int(x.strip()) for x in entrada.split(",")]
            if len(lista) == 0:
                print("La lista no puede estar vacía.")
                continue
            break
        except ValueError:
            print("Por favor ingrese números enteros separados por comas.")
    
    print(f"\nLista ingresada: {lista}")
    print(f"Tamaño de la lista: {len(lista)}")
    
    while True:
        try:
            pi = int(input(f"\nIngrese la posición inicial PI (1 a {len(lista)}): "))
            if pi < 1 or pi > len(lista):
                print(f"La posición debe estar entre 1 y {len(lista)}.")
                continue
            break
        except ValueError:
            print("Por favor ingrese un número entero válido.")
    
    while True:
        try:
            pf = int(input(f"Ingrese la posición final PF ({pi} a {len(lista)}): "))
            if pf < pi or pf > len(lista):
                print(f"La posición final debe estar entre {pi} y {len(lista)}.")
                continue
            break
        except ValueError:
            print("Por favor ingrese un número entero válido.")
    
    resultado = suma_recursiva(lista, pi, pf)
    
    elementos_sumados = lista[pi-1:pf]
    suma_str = " + ".join(map(str, elementos_sumados))
    
    print(f"\nElementos sumados (posición {pi} a {pf}): {elementos_sumados}")
    print(f"Resultado = {suma_str} = {resultado}")


if __name__ == "__main__":
    main()
