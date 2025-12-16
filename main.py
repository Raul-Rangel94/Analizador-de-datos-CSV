from CSV.analizador_csv import AnalizadorCSV
import numpy as np
from algebra.calculadora import Calculadora as CA
lector = AnalizadorCSV(r"data/datos.csv")

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]]) 

print(CA.sumar(A, B))
print(CA.multiplicar(A, B))
print(CA.transpuesta(A))

vector = np.array([3, 4])
print(CA.norma_vector(vector))
print(CA.normalizar_vector(vector))