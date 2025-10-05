from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField
from wtforms import IntegerField, DecimalField 
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange

class ProductoForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired(), Length(max=120)])
    
    cantidad = IntegerField('Cantidad', validators=[
        DataRequired('La cantidad es requerida.'),
        NumberRange(min=0, message='La cantidad debe ser un número entero positivo o cero.')
    ])
    
    precio = DecimalField('Precio', validators=[
        DataRequired('El precio es requerido.'),
        NumberRange(min=0.01, message='El precio debe ser un valor positivo.')
    ], places=2)
    
    categoria = SelectField('Categoría', validators=[DataRequired(message='Debe seleccionar una categoría.')])
    submit = SubmitField('Guardar')

class RegistroForm(FlaskForm):
    idusuario = StringField('Cédula', validators=[DataRequired(), Length(max=10)])
    nombre = StringField('Nombre', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=225)])
    password = PasswordField('Contraseña', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirmar Contraseña', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Registrar')

class LoginForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired(), Length(max=100)])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    submit = SubmitField('Ingresar')

