class Contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def __str__(self):
        return f"{self.nombre} | Tel: {self.telefono} | Correo: {self.correo}"


c1 = Contacto("Ana Lopez", "6862916699", "ana@correo.com")
print(c1)
print(c1.nombre)