from flask import Blueprint, render_template, request, redirect, url_for
from app.controllers.prestamo_controller import PrestamoController

prestamo_bp = Blueprint('prestamo', __name__)
prestamo_controller = PrestamoController()

@prestamo_bp.route('/prestamos', methods=['GET', 'POST'])
def prestamos():
    if request.method == 'POST':
        prestamo_data = {
            'id_libro': int(request.form['id_libro']),
            'id_usuario': int(request.form['id_usuario']),
            'fecha_prestamo': request.form['fecha_prestamo'],
            'fecha_devolucion': None
        }
        prestamo_controller.create(prestamo_data)
        return redirect(url_for('prestamo.prestamos'))

    prestamos = prestamo_controller.get_all()
    return render_template('prestamos.html', prestamos=[prestamo.to_dict() for prestamo in prestamos])