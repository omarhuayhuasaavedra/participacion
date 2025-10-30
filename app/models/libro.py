class Libro:
    def __init__(self, id, titulo, autor, anio, disponible=True):
        self.id = id
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = disponible

    @staticmethod
    def from_dict(data):
        return Libro(
            id=data.get('id'),
            titulo=data.get('titulo'),
            autor=data.get('autor'),
            anio=data.get('anio'),
            disponible=data.get('disponible', True)
        )

    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'autor': self.autor,
            'anio': self.anio,
            'disponible': self.disponible
        }