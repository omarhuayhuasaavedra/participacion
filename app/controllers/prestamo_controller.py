from app.models.prestamo import Prestamo

class PrestamoController:
    def __init__(self):
        self.prestamos = []

    def get_all(self):
        return self.prestamos

    def create(self, prestamo_data):
        prestamo_data['id'] = len(self.prestamos) + 1
        nuevo_prestamo = Prestamo.from_dict(prestamo_data)
        self.prestamos.append(nuevo_prestamo)
        return nuevo_prestamo

    def get_by_id(self, id):
        return next((prestamo for prestamo in self.prestamos if prestamo.id == id), None)

    def register_devolucion(self, id, fecha_devolucion):
        prestamo = self.get_by_id(id)
        if prestamo:
            prestamo.fecha_devolucion = fecha_devolucion
            return prestamo
        return None