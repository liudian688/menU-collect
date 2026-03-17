from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class CollectUser(db.Model):
    __tablename__ = 'collect_user'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(200), unique=True, nullable=False)
    password = db.Column(db.String(225), nullable=False)
