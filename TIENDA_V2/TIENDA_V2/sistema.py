from cliente import Cliente
from producto import Producto
from proveedor import Proveedor
from orden_pedido import OrdenPedido
from orden_compra import OrdenCompra
from factura import Factura
from repositorio import Repositorio

class Sistema:
    def __init__(self):
        self.repo = Repositorio()
        # --- Cargar datos al iniciar desde CSV ---
        self.clientes = self.repo.cargar_csv("clientes", Cliente)
        self.productos = self.repo.cargar_csv("productos", Producto)
        self.proveedores = self.repo.cargar_csv("proveedores", Proveedor)
        self.ordenes_pedido = self.repo.cargar_csv("ordenes_pedido", OrdenPedido)
        self.ordenes_compra = self.repo.cargar_csv("ordenes_compra", OrdenCompra)
        self.facturas = self.repo.cargar_csv("facturas", Factura)

    # Métodos para registrar y guardar al instante
    def registrar_cliente(self, id_cliente, nombre, direccion, telefono):
        cliente = Cliente(id_cliente, nombre, direccion, telefono)
        self.clientes.append(cliente)
        self.repo.guardar_csv("clientes", self.clientes)
        return cliente

    def registrar_producto(self, id_producto, nombre, precio, stock):
        producto = Producto(id_producto, nombre, precio, stock)
        self.productos.append(producto)
        self.repo.guardar_csv("productos", self.productos)
        return producto

    def registrar_proveedor(self, id_proveedor, nombre, contacto):
        proveedor = Proveedor(id_proveedor, nombre, contacto)
        self.proveedores.append(proveedor)
        self.repo.guardar_csv("proveedores", self.proveedores)
        return proveedor

    # --- NUEVO: Listar datos desde CSV como DataFrame ---
    def listar_csv(self, nombre_archivo):
        df = self.repo.obtener_dataframe(nombre_archivo)
        if df.empty:
            print(f"No hay datos en {nombre_archivo}")
        else:
            print(df)
        return df
