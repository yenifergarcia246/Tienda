class Cliente:
    def __init__(self, id_cliente, nombre, direccion, telefono):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono

    def __str__(self):
        return f"Cliente: {self.nombre} - {self.telefono}"
    
    # --- NUEVO: Convertir a dict para CSV
    def to_dict(self):
        return {
            "id_cliente": self.id_cliente,
            "nombre": self.nombre,
            "direccion": self.direccion,
            "telefono": self.telefono
        }

# --- NUEVO: Crear objeto desde un dict (CSV → Objeto)
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id_cliente"],
            data["nombre"],
            data["direccion"],
            data["telefono"]
        )
    