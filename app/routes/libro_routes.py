from flask import Blueprint, render_template, request, redirect, url_for
from app.controllers.libro_controller import LibroController

libro_bp = Blueprint('libro', __name__)
libro_controller = LibroController()

@libro_bp.route('/libros', methods=['GET', 'POST'])
def libros():
    if request.method == 'POST':
        libro_data = {
            'titulo': request.form['titulo'],
            'autor': request.form['autor'],
            'anio': int(request.form['anio']),
            'disponible': True
        }
        libro_controller.create(libro_data)
        return redirect(url_for('libro.libros'))

    autor = request.args.get('autor', '')
    disponible = request.args.get('disponible')

    libros = libro_controller.get_all()
    if autor:
        libros = libro_controller.filter_by_autor(autor)
    if disponible is not None:
        disponible = disponible == '1'
        libros = libro_controller.filter_by_disponible(disponible)

    return render_template('libros.html', libros=[libro.to_dict() for libro in libros])

@libro_bp.route('/update_libro/<int:id>', methods=['GET', 'POST'])
def update_libro(id):
    if request.method == 'POST':
        libro_data = {
            'titulo': request.form['titulo'],
            'autor': request.form['autor'],
            'anio': int(request.form['anio']),
            'disponible': 'disponible' in request.form
        }
        libro_controller.update(id, libro_data)
        return redirect(url_for('libro.libros'))

    libro = libro_controller.get_by_id(id)
    return render_template('update_libro.html', libro=libro.to_dict() if libro else None)

@libro_bp.route('/delete_libro/<int:id>')
def delete_libro(id):
    libro_controller.delete(id)
    return redirect(url_for('libro.libros'))