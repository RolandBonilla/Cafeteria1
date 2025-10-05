from flask import Flask, render_template, request, redirect, url_for, flash
from forms import ProductoForm, RegistroForm, LoginForm
from models.models import User
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key'

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@app.context_processor
def inject_now():
    return {'now': datetime.utcnow}

@login_manager.user_loader
def load_user(user_id):
    return User.obtener_por_idusuario(user_id)

@app.route('/')
def index():
    return render_template('index.html', title='Inicio')

@app.route('/about/')
def about():
    return render_template('about.html', title='Acerca de')

@app.route('/contacto/')
def contacto():
    return render_template('contacto.html', title='Contacto')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    form = RegistroForm()
    if form.validate_on_submit():
        # Aquí puedes agregar lógica para registrar usuario en base de datos, hashear contraseña etc.
        flash('Registro simulado correctamente. Por favor, inicia sesión.', 'success')
        return redirect(url_for('login'))
    elif request.method == 'POST':
        for field, errors in form.errors.items():
            for error in errors:
                flash(f'Error en el campo {field}: {error}', 'danger')
    return render_template('registro.html', form=form, title='Registro')

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        nombre = form.nombre.data
        password = form.password.data

        user = User.query.filter_by(nombre=nombre).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('¡Inicio de sesión exitoso!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('index'))
        else:
            flash('Nombre o contraseña incorrectos', 'danger')
    return render_template('login.html', form=form, title='Iniciar Sesión')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión.', 'info')
    return redirect(url_for('index'))

@app.route('/productos')
@login_required
def listar_productos():
    productos = []  # Aquí puedes poner lista real o simulada
    return render_template('products/list.html', title='Productos', productos=productos)

@app.route('/productos/nuevo', methods=['GET', 'POST'])
@login_required
def crear_producto():
    form = ProductoForm()
    if form.validate_on_submit():
        flash('Producto agregado correctamente (simulado).', 'success')
        return redirect(url_for('listar_productos'))
    return render_template('products/form.html', title='Nuevo producto', form=form, modo='crear')

@app.route('/productos/<int:pid>/editar', methods=['GET', 'POST'])
@login_required
def editar_producto(pid):
    form = ProductoForm()
    if form.validate_on_submit():
        flash('Producto editado correctamente (simulado).', 'success')
        return redirect(url_for('listar_productos'))
    return render_template('products/form.html', title='Editar producto', form=form, modo='editar', pid=pid)

@app.route('/productos/<int:pid>/eliminar', methods=['POST'])
@login_required
def eliminar_producto(pid):
    flash('Producto eliminado correctamente (simulado).', 'success')
    return redirect(url_for('listar_productos'))

if __name__ == '__main__':
    app.run(debug=True)
