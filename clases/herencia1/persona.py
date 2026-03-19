class Persona(object):
    def __init__(self,nombres,apellidos,documento,tipo):
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento = documento
        self.tipo = tipo


    def __str__(self):
        return self.nombres + " " + self.apellidos + " " + self.documento + " " + self.tipo
