from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models.models import Equipment, Maintenance
from app import db

aluno_bp = Blueprint('aluno', __name__)

@aluno_bp.route('/manutencao', methods=['GET', 'POST'])
@login_required
def registrar_manutencao():
    if request.method == 'POST':
        equipment_id = request.form.get('equipment_id')
        technician = request.form.get('technician')
        components = request.form.get('components')
        
        # TRATAMENTO DE VALORES (Correção de vírgula e erro de digitação):
        try:
            cost_input = request.form.get('cost')
            if cost_input:
                # Troca vírgula por ponto (padrão brasileiro -> padrão americano)
                cost = float(cost_input.replace(',', '.'))
            else:
                cost = 0.0
        except ValueError:
            # Se o aluno digitar letras ou algo inválido, assume custo zero para não travar
            cost = 0.0

        description = request.form.get('description')
        m_type = request.form.get('maintenance_type')
        status = request.form.get('status')
        
        maintenance = Maintenance(
            equipment_id=equipment_id,
            user_id=current_user.id,
            technician=technician,
            components_replaced=components,
            cost=cost,
            description=description,
            maintenance_type=m_type
        )
        
        # Atualizar status do equipamento
        equipment = Equipment.query.get(equipment_id)
        if equipment:
            equipment.status = status
            
        db.session.add(maintenance)
        db.session.commit()
        flash('Registro de manutenção salvo com sucesso!', 'success')
        return redirect(url_for('main.dashboard'))
        
    equipments = Equipment.query.all()
    return render_template('aluno/manutencao.html', equipments=equipments)
