# Sistema de Gestión de Biblioteca Digital

Este es un sistema de gestión bibliotecaria que permite administrar libros y préstamos de manera eficiente.

## Características

- Gestión completa de libros (agregar, editar, eliminar)
- Control de préstamos y devoluciones
- Interfaz responsive y amigable
- Sistema de búsqueda y filtrado
- Diseño moderno con Bootstrap 5

## Tecnologías Utilizadas

- HTML5
- CSS3
- Bootstrap 5
- Python (Backend)
- Font Awesome (Iconos)

## Estructura del Proyecto

```
templates/
├── base.html          # Plantilla base con la estructura común
├── index.html         # Página principal
├── libros.html        # Gestión de libros
├── prestamos.html     # Control de préstamos
└── update_libro.html  # Formulario de actualización de libros
```

## Instalación

1. Clona el repositorio:
```bash
git clone [URL_DEL_REPOSITORIO]
```

2. Navega al directorio del proyecto:
```bash
cd [NOMBRE_DEL_DIRECTORIO]
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

1. Inicia el servidor:
```bash
python app.py
```

2. Abre tu navegador y visita:
```
http://localhost:8000
```

## Contribución

1. Haz un Fork del proyecto
2. Crea una rama para tu función: `git checkout -b nueva-funcion`
3. Commit tus cambios: `git commit -m 'Agrega nueva función'`
4. Push a la rama: `git push origin nueva-funcion`
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.