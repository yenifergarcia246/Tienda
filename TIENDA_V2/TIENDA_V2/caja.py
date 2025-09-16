class Caja:
    def __init__(self):
        self.saldo = 0

    def agregar_dinero(self, monto):
        self.saldo += monto

    def retirar_dinero(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

    def __str__(self):
        return f"Saldo actual: ${self.saldo}"
