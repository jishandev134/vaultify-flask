from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Create a single SQLAlchemy instance to use in the app
db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"  # optional, just to be explicit

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(140), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # One user can have many vault items
    vault_items = db.relationship("VaultItem", backref="user", lazy=True)

class VaultItem(db.Model):
    __tablename__ = "vault_items"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)

    # We'll store encrypted content here as bytes
    encrypted_data = db.Column(db.LargeBinary, nullable=False)

    category = db.Column(db.String(50), default="note")  # 'note', 'password', etc.
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Foreign key to users.id
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
