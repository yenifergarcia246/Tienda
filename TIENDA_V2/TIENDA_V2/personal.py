class Personal:
    def __init__(self, id_personal, nombre, cargo):
        self.id_personal = id_personal
        self.nombre = nombre
        self.cargo = cargo

    def __str__(self):
        return f"{self.nombre} - {self.cargo}"
