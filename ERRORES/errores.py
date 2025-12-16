'''
Docstring for Analizador_datos-CSV.ERRORES.errores
Contenedor de excepciones y errores que pueda haber en la aplicacion
compartido entre todas las clases.
'''

class ArchivoNoEncontradoError(Exception):
    pass

class FormatoInvalidoError(Exception):
    pass

class ColumnaInexistenteError(Exception):
    pass

class DatoInvalidoError(Exception):
    pass

class MatrizVaciaError(Exception):
    pass

class FilaVaciaError(Exception):
    pass

class MultiplicacionNoPermitidaError(Exception):
    pass
