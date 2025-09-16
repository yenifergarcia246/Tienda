class Producto:
    # ---------- Constructor ----------
    def __init__(self, id_producto, nombre, precio, stock):
        # Se inicializan los atributos básicos del producto
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    # ---------- Actualizar stock ----------
    def actualizar_stock(self, cantidad):
        # Permite modificar el stock actual sumando la cantidad recibida
        self.stock += cantidad

    # ---------- Representación del objeto ----------
    def __str__(self):
        # Devuelve una representación en texto del producto con nombre, precio y stock
        return f"{self.nombre} - ${self.precio} (Stock: {self.stock})"

    # ---------- Bloque: Conversión a diccionario ----------
    def to_dict(self):
        # Convierte el objeto Producto a un diccionario
        # Esto es útil para guardar datos en CSV o JSON
        return {
            "id_producto": self.id_producto,
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock
        }

    # ---------- Crear objeto desde diccionario ----------
    @classmethod
    def from_dict(cls, data):
        # Crea un objeto Producto a partir de un diccionario con datos
        # Se asegura de convertir precio a float y stock a int
        return cls(
            data["id_producto"],
            data["nombre"],
            float(data["precio"]),
            int(data["stock"])
        )