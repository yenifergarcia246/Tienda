class OrdenPedido:
    def __init__(self, id_pedido, cliente, productos):
        self.id_pedido = id_pedido
        self.cliente = cliente
        self.productos = productos  

    def __str__(self):
        return f"Pedido {self.id_pedido} - Cliente: {self.cliente.nombre}"


    def to_dict(self):
        return {
            "id_pedido": self.id_pedido,
            "cliente": self.cliente.nombre,
            "productos": ";".join([p.nombre for p in self.productos])
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id_pedido"],
            type("ClienteMock", (), {"nombre": data["cliente"]}),
            [type("ProductoMock", (), {"nombre": n}) for n in data["productos"].split(";")] if data["productos"] else []
        )