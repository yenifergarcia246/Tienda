class Proveedor:
    def __init__(self, id_proveedor, nombre, contacto):
        self.id_proveedor = id_proveedor
        self.nombre = nombre
        self.contacto = contacto

    def __str__(self):
        return f"Proveedor: {self.nombre}"

    def to_dict(self):
        return {
            "id_proveedor": self.id_proveedor,
            "nombre": self.nombre,
            "contacto": self.contacto
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id_proveedor"],
            data["nombre"],
            data["contacto"]
        )
