'''
Docstring for Analizador_datos-CSV.BASE.analizador_base
El corazon de la aplicacion, contendra la clase padre que heredara a las
hijas en todo el proyecto.
'''
from ERRORES.errores import ArchivoNoEncontradoError, FormatoInvalidoError, ColumnaInexistenteError
import os

class AnalizadorBase:
    """
    Esta es la clase padre de todos los analizadores de datos:
    Valida rutas y formatos de archivo. 
    """
    def __init__(self, ruta):
        self.ruta = ruta

    def validar_archivo(self):
        '''
        Verifica que el archivo existe y sea CSV.
        Lanza excepciones personalizadas si no cumple.
        '''
        # Valida el formato
        if not self.ruta.lower().endswith(".csv"):
            raise FormatoInvalidoError(
                f"El archivo '{self.ruta}' no es un CSV.")
        # Valida el archivo
        if not os.path.exists(self.ruta):
            raise ArchivoNoEncontradoError(
                f"El archivo '{self.ruta}' no existe.")
        return True, FormatoInvalidoError, ArchivoNoEncontradoError
    