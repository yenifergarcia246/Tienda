class OrdenCompra:
    def __init__(self, id_orden, proveedor, productos):
        self.id_orden = id_orden
        self.proveedor = proveedor
        self.productos = productos  

    def __str__(self):
        return f"Orden de Compra {self.id_orden} - Proveedor: {self.proveedor.nombre}"


    def to_dict(self):
        return {
            "id_orden": self.id_orden,
            "proveedor": self.proveedor.nombre,
            "productos": ";".join([p.nombre for p in self.productos])
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id_orden"],
            type("ProveedorMock", (), {"nombre": data["proveedor"]}),
            [type("ProductoMock", (), {"nombre": n}) for n in data["productos"].split(";")] if data["productos"] else []
        )