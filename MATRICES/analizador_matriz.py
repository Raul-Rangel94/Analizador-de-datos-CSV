import numpy as np
class AnalizadorMatrices:

    def validar_matriz(self, matriz):
        if not matriz or not isinstance(matriz, list):
            raise ValueError("La matriz esta vacia o no es valida")
        longitud = len(matriz[0])
        for fila in matriz:
            if len(fila) != longitud:
                raise ValueError("La matriz tiene filas de diferente tamano")

    def validar_matrices(self, m1, m2):
        self.validar_matriz(m1)
        self.validar_matriz(m2)

        if len(m1) != len(m2) or len(m1[0]) != len(m2[0]):
            raise ValueError("Las matrices no tienen la misma dimension")

    def sumar_matrices(self, m1, m2):
        self.validar_matrices(m1,m2)
        return np.ndarray(m1) + np.ndarray(m2)

    def restar_matrices(self, m1, m2):
        self.validar_matrices(m1,m2)
        return np.ndarray(m1) - np.ndarray(m2)

    def multiplicar_escalar(self, matriz, valor):
        self.validar_matriz(matriz)
        return np.ndarray(matriz) * valor

    def multiplicar_matrices(self, m1, m2):
        self.validar_matriz(m1)
        self.validar_matriz(m1)
        m1 = np.array(m1)
        m2 = np.array(m2)
        if m1.shape != m2.shape:
            raise ValueError("No se pueden multiplicar: dimensiones incompatibles")
        return m1 @ m2

    def transponer(self, matriz):
        self.validar_matriz(matriz)
        return np.array(matriz).T
    
