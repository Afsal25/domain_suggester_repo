from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class DomainListener(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    domain = db.Column(db.String(200), unique=True)
    email = db.Column(db.String(200))