
import os
os.system("cls")

class TimSort:

    def ordenar_insercion(self, lista, inicio, final):

        for i in range(inicio + 1, final + 1):
            actual = lista[i]
            j = i - 1

            while j >= inicio and lista[j] > actual:
                lista[j + 1] = lista[j]
                j -= 1

            lista[j + 1] = actual

    def mezclar(self, lista, inicio, mitad, final):

        izquierda = lista[inicio:mitad + 1]
        derecha = lista[mitad + 1:final + 1]

        i = 0
        j = 0
        k = inicio

        while i < len(izquierda) and j < len(derecha):

            if izquierda[i] <= derecha[j]:
                lista[k] = izquierda[i]
                i += 1
            else:
                lista[k] = derecha[j]
                j += 1

            k += 1

        while i < len(izquierda):
            lista[k] = izquierda[i]
            i += 1
            k += 1

        while j < len(derecha):
            lista[k] = derecha[j]
            j += 1
            k += 1

    def ordenar(self, lista):

        n = len(lista)
        tamaño = 32

        # Ordenar grupos pequeños
        for inicio in range(0, n, tamaño):
            final = min(inicio + tamaño - 1, n - 1)

            self.ordenar_insercion(lista, inicio, final)

        # Combinar los grupos
        tamaño_actual = tamaño

        while tamaño_actual < n:

            for inicio in range(0, n, tamaño_actual * 2):

                mitad = inicio + tamaño_actual - 1
                final = min(inicio + tamaño_actual * 2 - 1, n - 1)

                if mitad < final:
                    self.mezclar(lista, inicio, mitad, final)

            tamaño_actual *= 2

        return lista


# Programa principal
numeros = [9, 3, 7, 1, 8, 2, 10, 5, 4, 6]

tim = TimSort()

print("Lista original:", numeros)
print("Lista ordenada:", tim.ordenar(numeros))
