import math
import numpy as np
class AnalizadorNumerico:
    def validar_vectores(self, v1, v2):
        if len(v1) != len(v2):
            raise ValueError("Los vectores no tienen la misma cantidad de valores")
            
    def validar_vector(self, v):
        if len(v) == 0:
            raise ValueError("El vector no puede estar vacio")
        
    def sumar_vectores(self, v1, v2):
        self.validar_vectores(v1,v2)
        return tuple(a + b for a, b in zip(v1,v2))

    def resta_vectores(self, v1, v2):
        self.validar_vectores(v1, v2)
        return tuple(a - b for a, b in zip(v1,v2))

    def dot_producto(self, v1,v2):
        self.validar_vectores(v1,v2)
        return np.dot(np.array(v1), np.array(v2))   #sum(a * b for a, b in zip(v1,v2))

    def norma(self, v):
        self.validar_vector(v)
        ##suma_cuadrados = sum( i ** 2 for i in v)
        return np.linalg.norm(v)     ##math.sqrt(suma_cuadrados)

    def normalizar_vector(self, v):
        self.validar_vector(v)
        magnitud = v / np.linalg.norm(v)
        return np.linalg.norm(magnitud)