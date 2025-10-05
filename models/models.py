from flask_login import UserMixin
from werkzeug.security import check_password_hash

class User(UserMixin):
    # Constructor simplificado sin conexión a BD
    def __init__(self, idusuario, nombre, email, password_hash):
        self.id = idusuario  # Flask-Login usa self.id
        self.nombre = nombre
        self.email = email
        self.password_hash = password_hash

    def verificar_password(self, password_plano: str) -> bool:
        return check_password_hash(self.password_hash, password_plano)

    # Métodos estáticos simulados para desarrollo sin BD
    @staticmethod
    def obtener_por_email(email):
        # Simulación: retorna un usuario fijo para cualquier email
        if email == "test@example.com":
            return User("1", "Usuario de Prueba", email, "pbkdf2:sha256:150000$Sal...hash...")
        return None

    @staticmethod
    def obtener_por_idusuario(idusuario):
        # Simulación: retorna un usuario fijo para cualquier idusuario
        if idusuario == "1":
            return User(idusuario, "Usuario de Prueba", "test@example.com", "pbkdf2:sha256:150000$Sal...hash...")
        return None
