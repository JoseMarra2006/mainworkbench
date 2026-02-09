from app import create_app, db
from app.models.models import User, Equipment, Maintenance
from datetime import datetime, timedelta, timezone

app = create_app()

def seed_database():
    with app.app_context():
        # Limpar banco de dados
        db.drop_all()
        db.create_all()

        # Criar Professor (Seed obrigatório)
        professor = User(username='professor_senai', email='professor@senai.br', role='professor')
        professor.set_password('senai123')
        db.session.add(professor)

        # Criar Aluno de teste
        aluno = User(username='aluno_teste', email='aluno@senai.br', role='aluno')
        aluno.set_password('aluno123')
        db.session.add(aluno)

        # Criar Equipamentos Iniciais
        equipamentos = [
            Equipment(name='Osciloscópio Digital', brand='Tektronix', code='OSC-001', status='Ok', bench_number=1),
            Equipment(name='Gerador de Funções', brand='Agilent', code='GEN-001', status='Ok', bench_number=1),
            Equipment(name='Fonte de Bancada', brand='Minipa', code='FON-001', status='Em manutenção', bench_number=2),
            Equipment(name='Multímetro Digital', brand='Fluke', code='MUL-001', status='Fora de calibração', bench_number=3),
            Equipment(name='Estação de Solda', brand='Weller', code='SOL-001', status='Ok', bench_number=4),
        ]
        
        for eq in equipamentos:
            db.session.add(eq)
        
        db.session.commit()

        # Adicionar algumas manutenções fictícias para a IA analisar futuramente
        m1 = Maintenance(
            equipment_id=3, 
            user_id=1, 
            technician='Carlos Silva', 
            components_replaced='Capacitores de filtragem', 
            cost=45.50, 
            description='Fonte apresentando ruído excessivo na saída.',
            maintenance_type='Corretiva',
            date=datetime.now(timezone.utc) - timedelta(days=30)
        )
        db.session.add(m1)
        db.session.commit()

        print("Banco de dados populado com sucesso!")

if __name__ == '__main__':
    seed_database()
