from BASE.analizador_base import AnalizadorBase
from ERRORES.errores import ArchivoNoEncontradoError, FormatoInvalidoError, ColumnaInexistenteError, DatoInvalidoError
from NUMERICO.analizador_numerico import AnalizadorNumerico
from MATRICES.analizador_matriz import AnalizadorMatrices
import csv
import numpy as np

class AnalizadorCSV(AnalizadorBase):
    '''
    Clase hija de AnalizadorBase, esta clase se encarga de leer un archivo CSV
    y lo almacena en memoria.
    '''
    def __init__(self, ruta, separador = ","):
        super().__init__(ruta)
        self.separador = separador
        self.encabezados = []
        self.filas = []
        self.numerico = AnalizadorNumerico()
        self.matrices = AnalizadorMatrices()

   
    def leer(self):
        '''
        Lee el archivo y valida si es un CSV, guarda y retiene 
        informacion del archivo 'Encabezados' y 'Filas'.
        '''
        try:
            self.validar_archivo()

            with open(self.ruta, encoding= 'utf-8') as f:
                reader = csv.DictReader(f)
                self.encabezados = reader.fieldnames
                self.filas = list(reader)
            return self.filas
        except ArchivoNoEncontradoError as e:
            print(f"Error: {e}")
        except FormatoInvalidoError as e:
            print(f"Error de formato: {e}")
    
    def filtrar(self, columna, valor):
        '''
        Filtra filas del csv por coincidencia exacta en una columna.

        :param columna: Nombre del valor en el encabezado.
        :param valor: Valor exacto a filtrar
        '''
        if columna not in self.encabezados:
            raise ColumnaInexistenteError(
                f"La columna '{columna}' no existe en el archivo"
            )
        return [fila for fila in self.filas if fila.get(columna) == valor]
    
    def buscar(self, columna, texto):
        '''
        Busca coincidencias parciales de un texto dado en un valor dentro de 
        una columna y regresa los valores en esa fila.

        :param columna: Nombre del encabezado en el que se debe buscar la coincidencia
        :param texto: Texto parcial a buscar
        '''
        resultado = []
        # Valida si el nombre de columna se encuentra en encabezados
        if columna not in self.encabezados:
            raise ColumnaInexistenteError(
                f"La columna '{columna}' no existe en el archivo.")
        # Busca coincidencias
        texto = texto.lower()
        return [
            fila for fila in self.filas
            if texto in str(fila.get(columna, "")).lower()
        ]
    
    def convertir_a_numero(self, valor):
        try:
            return float(valor)
        except ValueError:
            raise DatoInvalidoError(f"Valor numerico no encontrado: '{valor}' ")
            
    
    def estadisticas(self, columna):
        '''
        Calcula estadisticas basicas: min, max y promedio sobre una columna
        numerica del CSV.
        '''
        # Valida si el nombre de columna se encuentra en encabezados
        if columna not in self.encabezados:
            raise ColumnaInexistenteError(
                f"La columna '{columna}' no existe en el archivo.")
        
        valores_convertidos = [
            self.convertir_a_numero(fila[columna])
            for fila in self.filas
            if fila[columna] != ""
        ]

        if not valores_convertidos:
            raise DatoInvalidoError("No hay valores numericos validos.")
        
        return {
            "Valor Maximo:" : max(valores_convertidos),
            "Valor minimo:" : min(valores_convertidos),
            "Promedio:" : sum(valores_convertidos) / len(valores_convertidos)
                }
    
    def obtener_columna(self, nombre):
        """
        Devuelve una columna del CSV como listade valores (strings).
        """
        if nombre not in self.encabezados:
            raise ColumnaInexistenteError(
                f"La columna '{nombre}' no existe.")
        return [fila[nombre] for fila in self.filas]
    
    def conv_numerico(self, fila):
        '''
        Convierte un vector(strings) a un vector numerico(float).
        '''
        col = self.obtener_columna(fila)
        vector = []
        for v in col:
            try:
                vector.append(float(v))
            except DatoInvalidoError:
                continue
        return vector
    
    #Metodos con herencia de AnalizadorNumerico
    '''
    Metodos que ayudan a convertir valores(strings) a valores(float) numericos con los que se crean vectores.
    Estos vectores a su vez se pueden usar en metodos para diferentes operaciones entre vectores, normalizador,
    dot product, norma, etc.
    '''
    def norma_columna(self, fila):
        vector = self.conv_numerico(fila)
        return self.numerico.norma(vector)
    
    def normalizar_columna(self, fila):
        vector = self.conv_numerico(fila)
        return self.numerico.normalizar_vector(vector)
    
    def similitud_columnas(self, colA, colB):
        v1 = self.conv_numerico(colA)
        v2 = self.conv_numerico(colB)
        return self.numerico.dot_producto(v1, v2)
    
    '''
    Metodos que ayudan a convertir valores de un CSV a una matriz o matrices numericas que se utilizan para
    hacer operaciones con metodos que se heredan desde MATRICES/analizador_matrices.py
    '''
    def obt_matriz_numerica(self, columnas):
        '''
        Docstring for obt_matriz_numerica
        
        :param self: Description
        :param columnas: Description
        '''
        matriz= []

        for fila in columnas:
            nueva_fila = []
            for col in columnas:
                try:
                    nueva_fila.append(float(fila[col]))
                except ValueError:
                    nueva_fila.append(0.0)
            matriz.append(nueva_fila)
        
        return matriz
    
    def transponer_columna(self, columnas):
        matriz = self.obt_matriz_numerica(columnas)
        return self.matrices.transponer(matriz)
    
    def multiplicar_columnas(self, columnas_A, columnas_B):
        A = self.obt_matriz_numerica(columnas_A)
        B = self.obt_matriz_numerica(columnas_B)
        return self.matrices.multiplicar_matrices(A, B)
    
    def obtener_numpy(self, columnas):
        if not self.filas:
            raise ValueError("No se han leído datos del archivo CSV.")
        DATOS = []
        for fila in self.filas:   
            nueva_fila = []
            for col in columnas:
                if col not in fila:
                    raise ColumnaInexistenteError(
                        f"La columna '{col}' no existe en el archivo."
                    )
                try:
                    nueva_fila.append(float(fila[col]))
                except ValueError:
                    raise DatoInvalidoError(
                        f"Valor no numerico encontrado en columna '{col}': '{fila[col]}' "
                    )
            DATOS.append(nueva_fila)
        
        return np.array(DATOS, dtype=float)
    
    


    