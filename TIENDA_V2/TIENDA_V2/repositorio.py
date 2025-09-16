import pandas as pd
import os

class Repositorio:
    def __init__(self, carpeta="data"):
        # Carpeta donde se guardaremos todos los archivos CSV
        self.carpeta = carpeta
        if not os.path.exists(carpeta):
            os.makedirs(carpeta)  # Crea la carpeta si no existe

    def guardar_csv(self, nombre_archivo, lista_objetos):
        """Convierte una lista de objetos en CSV usando to_dict()"""
        if not lista_objetos:
            return
        data = [obj.to_dict() for obj in lista_objetos]
        df = pd.DataFrame(data)
        ruta = f"{self.carpeta}/{nombre_archivo}.csv"
        df.to_csv(ruta, index=False)

    def cargar_csv(self, nombre_archivo, clase):
        """Lee un CSV y lo convierte en lista de objetos usando from_dict()"""
        ruta = f"{self.carpeta}/{nombre_archivo}.csv"
        if not os.path.exists(ruta):
            return []
        df = pd.read_csv(ruta)
        return [clase.from_dict(row) for _, row in df.iterrows()]

    def obtener_dataframe(self, nombre_archivo):
        """Devuelve un DataFrame con el contenido del CSV"""
        ruta = f"{self.carpeta}/{nombre_archivo}.csv"
        if os.path.exists(ruta):
            return pd.read_csv(ruta)
        return pd.DataFrame()  # Si no hay datos, devolver DATAFRAME vacío