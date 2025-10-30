from app.models.libro import Libro

class LibroController:
    def __init__(self):
        self.libros = []
        self._init_sample_data()

    def _init_sample_data(self):
        sample_libros = [
            {'id': 1, 'titulo': 'Don Quijote de la Mancha', 'autor': 'Miguel de Cervantes', 'anio': 1605},
            {'id': 2, 'titulo': 'Cien años de soledad', 'autor': 'Gabriel García Márquez', 'anio': 1967},
            {'id': 3, 'titulo': 'La casa de los espíritus', 'autor': 'Isabel Allende', 'anio': 1982}
        ]
        for libro_data in sample_libros:
            self.libros.append(Libro.from_dict(libro_data))

    def get_all(self):
        return self.libros

    def get_by_id(self, id):
        return next((libro for libro in self.libros if libro.id == id), None)

    def create(self, libro_data):
        libro_data['id'] = len(self.libros) + 1
        nuevo_libro = Libro.from_dict(libro_data)
        self.libros.append(nuevo_libro)
        return nuevo_libro

    def update(self, id, libro_data):
        libro = self.get_by_id(id)
        if libro:
            libro.titulo = libro_data.get('titulo', libro.titulo)
            libro.autor = libro_data.get('autor', libro.autor)
            libro.anio = libro_data.get('anio', libro.anio)
            libro.disponible = libro_data.get('disponible', libro.disponible)
            return libro
        return None

    def delete(self, id):
        self.libros = [libro for libro in self.libros if libro.id != id]

    def filter_by_autor(self, autor):
        return [libro for libro in self.libros if autor.lower() in libro.autor.lower()]

    def filter_by_disponible(self, disponible):
        return [libro for libro in self.libros if libro.disponible == disponible]