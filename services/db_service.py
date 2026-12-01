import sqlite3
from flask import g


class DBService:
    def __init__(self, app, schema_path, db_path):
        self._app = None
        self._db_path = None
        self._init_service(app, schema_path, db_path)

    def _init_service(self, app, schema_path, db_path):
        self._app = app
        self._db_path = db_path
        
        app.teardown_appcontext(self._close_db)

        with app.app_context():
            with app.open_resource(schema_path) as schema_file:
                self.get_db().executescript(schema_file.read().decode("utf-8"))

    def get_db(self):
        if "db" not in g:
            g.db = sqlite3.connect(self._db_path)
            g.db.row_factory = sqlite3.Row
        return g.db

    def _close_db(self, error=None):
        db = g.pop("db", None)
        if db is not None:
            db.close()