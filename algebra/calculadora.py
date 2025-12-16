import numpy as np
from algebra.excepciones import DimensionError, OperacionError, TipoDatoError

class Calculadora:
    @staticmethod
    def sumar(matriz_a: np.ndarray, matriz_b: np.ndarray) -> np.ndarray:
        if matriz_a.shape != matriz_b.shape:
            raise DimensionError("Las dimensiones de las matrices no coinciden para la suma.")
        return matriz_a + matriz_b

    @staticmethod
    def multiplicar(matriz_a: np.ndarray, matriz_b: np.ndarray) -> np.ndarray:
        if matriz_a.shape[1] != matriz_b.shape[0]:
            raise DimensionError("Las dimensiones de las matrices no son compatibles para la multiplicación.")
        return matriz_a @ matriz_b

    @staticmethod
    def transpuesta(matriz_a: np.ndarray) -> np.ndarray:
        return matriz_a.T
    
    @staticmethod
    def norma_vector(escalar: float) -> float:
        return np.linalg.norm(escalar)
    
    @staticmethod
    def normalizar_vector(v: np.ndarray) -> np.ndarray:
        norma = np.linalg.norm(v)
        if norma == 0:
            raise OperacionError("No se puede normalizar un vector nulo.")
        return v / norma