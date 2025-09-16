class Factura:
    def __init__(self, id_factura, cliente, total):
        self.id_factura = id_factura
        self.cliente = cliente
        self.total = total

    def __str__(self):
        return f"Factura {self.id_factura} - Cliente: {self.cliente.nombre} - Total: ${self.total}"

    def to_dict(self):
        return {
            "id_factura": self.id_factura,
            "cliente": self.cliente.nombre,
            "total": self.total
        }

    @classmethod
    def from_dict(cls, data):
        # Aquí el cliente es solo el nombre, no el objeto original
        return cls(
            data["id_factura"],
            type("ClienteMock", (), {"nombre": data["cliente"]}),
            float(data["total"])
        )