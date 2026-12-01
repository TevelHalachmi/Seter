import sqlite3
from models import UserModel
from werkzeug.security import generate_password_hash, check_password_hash


class AuthService:
    def __init__(self):
        self._db_service = None

    def init_service(self, db_service, login_manager):
        self._db_service = db_service
        login_manager.user_loader(self.load_user_from_id)

    def _get_user_by_email(self, email):
        return self._db_service.get_db().execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()

    def _get_user_by_id(self, user_id):
        return self._db_service.get_db().execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        ).fetchone()

    def _insert_user(self, email, password_hash):
        db = self._db_service.get_db()
        try:
            cursor = db.execute(
                "INSERT INTO users (email, password_hash) VALUES (?, ?)",
                (email, password_hash),
            )
            db.commit()
        except sqlite3.IntegrityError:
            return None
        return cursor.lastrowid

    def create_user(self, email, password):
        return UserModel(self._insert_user(
            email.strip().lower(),
            generate_password_hash(password),
        ))

    def authenticate(self, email, password):
        user = self._get_user_by_email(email.strip().lower())
        if user and check_password_hash(user.password_hash, password):
            return user
        
        return None

    def load_user_from_id(self, user_id):
        row = self.get_user_by_id(int(user_id))
        return UserModel(row) if row else None
    
    def load_user_from_email(self, user_email):
        row = self._get_user_by_email(user_email)
        return UserModel(row) if row else None