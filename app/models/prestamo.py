class Prestamo:
    def __init__(self, id, id_libro, id_usuario, fecha_prestamo, fecha_devolucion=None):
        self.id = id
        self.id_libro = id_libro
        self.id_usuario = id_usuario
        self.fecha_prestamo = fecha_prestamo
        self.fecha_devolucion = fecha_devolucion

    @staticmethod
    def from_dict(data):
        return Prestamo(
            id=data.get('id'),
            id_libro=data.get('id_libro'),
            id_usuario=data.get('id_usuario'),
            fecha_prestamo=data.get('fecha_prestamo'),
            fecha_devolucion=data.get('fecha_devolucion')
        )

    def to_dict(self):
        return {
            'id': self.id,
            'id_libro': self.id_libro,
            'id_usuario': self.id_usuario,
            'fecha_prestamo': self.fecha_prestamo,
            'fecha_devolucion': self.fecha_devolucion
        }