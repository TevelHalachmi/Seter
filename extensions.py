from flask_wtf.csrf import CSRFProtect
from flask_login import LoginManager
from  services.auth_service import AuthService


login_manager = LoginManager()
csrf = CSRFProtect()
auth_service = AuthService()