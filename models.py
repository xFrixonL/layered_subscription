class Subscription:
    def __init__(self, id, nombre, email, plan, total=0.0):
        self.id = id
        self.nombre = nombre
        self.email = email
        self.plan = plan
        self.total = total

    def to_dict(self):
        """Convierte la instancia a un diccionario para guardarlo en JSON."""
        return self.__dict__