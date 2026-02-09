from datetime import datetime, timezone
from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), nullable=False) # 'professor' ou 'aluno'
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_professor(self):
        return self.role == 'professor'

class Equipment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    brand = db.Column(db.String(50), nullable=False)
    code = db.Column(db.String(50), unique=True, nullable=False) # QR Code data
    status = db.Column(db.String(30), default='Ok') # 'Ok', 'Em manutenção', 'Fora de calibração'
    bench_number = db.Column(db.Integer, nullable=False)
    last_calibration = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    
    maintenances = db.relationship('Maintenance', backref='equipment', lazy=True)

class Maintenance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    technician = db.Column(db.String(100), nullable=False)
    components_replaced = db.Column(db.Text)
    cost = db.Column(db.Float, default=0.0)
    description = db.Column(db.Text, nullable=False)
    maintenance_type = db.Column(db.String(20)) # 'Preventiva' ou 'Corretiva'

    user = db.relationship('User', backref='maintenances')
