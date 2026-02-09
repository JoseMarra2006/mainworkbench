from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.models import Equipment, Maintenance

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@main_bp.route('/dashboard')
@login_required
def dashboard():
    equipments = Equipment.query.all()
    # Agrupar por bancada para o painel visual
    benches = {}
    for eq in equipments:
        if eq.bench_number not in benches:
            benches[eq.bench_number] = []
        benches[eq.bench_number].append(eq)
    
    return render_template('common/dashboard.html', benches=benches)
