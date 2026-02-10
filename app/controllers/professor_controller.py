from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models.models import Equipment, User, Maintenance
from app import db
from functools import wraps
from app.controllers.qrcode_service import QRCodeService

professor_bp = Blueprint('professor', __name__)

def professor_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_professor():
            flash('Acesso restrito a professores.', 'danger')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated_function

@professor_bp.route('/equipamentos', methods=['GET', 'POST'])
@login_required
@professor_required
def gerenciar_equipamentos():
    if request.method == 'POST':
        name = request.form.get('name')
        brand = request.form.get('brand')
        code = request.form.get('code')
        bench = request.form.get('bench_number')
        
        new_eq = Equipment(name=name, brand=brand, code=code, bench_number=bench)
        db.session.add(new_eq)
        db.session.commit()
        flash('Equipamento cadastrado com sucesso!', 'success')
        
    equipments = Equipment.query.all()
    return render_template('professor/equipamentos.html', equipments=equipments)

@professor_bp.route('/equipamentos/editar/<int:id>', methods=['GET', 'POST'])
@login_required
@professor_required
def editar_equipamento(id):
    equipment = Equipment.query.get_or_404(id)
    
    if request.method == 'POST':
        equipment.name = request.form.get('name')
        equipment.brand = request.form.get('brand')
        equipment.code = request.form.get('code')
        equipment.bench_number = request.form.get('bench_number')
        equipment.status = request.form.get('status') # Permite corrigir o status manualmente
        
        db.session.commit()
        flash('Informações do equipamento atualizadas com sucesso!', 'success')
        return redirect(url_for('professor.gerenciar_equipamentos'))
        
    return render_template('professor/editar_equipamento.html', equipment=equipment)

@professor_bp.route('/alunos')
@login_required
@professor_required
def listar_alunos():
    alunos = User.query.filter_by(role='aluno').all()
    return render_template('professor/alunos.html', alunos=alunos)

@professor_bp.route('/ia-analise')
@login_required
@professor_required
def ia_analise():
    from app.controllers.ai_service import AIService
    ai = AIService()
    analise = ai.analyze_maintenance_history()
    return render_template('professor/ia_analise.html', analise=analise)

@professor_bp.route('/qrcode/<int:eq_id>')
@login_required
@professor_required
def visualizar_qrcode(eq_id):
    equipamento = Equipment.query.get_or_404(eq_id)
    qr_base64 = QRCodeService.gerar_qrcode_equipamento(equipamento)
    return render_template('professor/qrcode_view.html', qr_code=qr_base64, equipamento=equipamento)