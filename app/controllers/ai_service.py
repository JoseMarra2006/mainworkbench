import os
from groq import Groq
from app.models.models import Equipment, Maintenance

class AIService:
    def __init__(self):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

    def analyze_maintenance_history(self):
        # Buscar dados para análise
        equipments = Equipment.query.all()
        maintenances = Maintenance.query.all()
        
        # Preparar contexto para a IA
        context = "Dados dos Equipamentos:\n"
        for eq in equipments:
            context += f"- ID: {eq.id}, Nome: {eq.name}, Marca: {eq.brand}, Status Atual: {eq.status}\n"
        
        context += "\nHistórico de Manutenções:\n"
        for m in maintenances:
            context += f"- Equipamento ID: {m.equipment_id}, Tipo: {m.maintenance_type}, Descrição: {m.description}, Data: {m.date}\n"
            
        prompt = f"""
        Você é um especialista em manutenção industrial do SENAI. 
        Analise os dados abaixo e identifique qual equipamento tem maior probabilidade de apresentar defeito em breve.
        Justifique sua resposta com base no histórico de falhas e no status atual.
        Seja conciso e profissional.
        
        {context}
        
        Retorne a análise em formato HTML simples (usando tags como <p>, <ul>, <li>, <strong>) para ser exibido diretamente no painel.
        """

        try:
            completion = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "Você é um assistente técnico especializado em manutenção preditiva."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=1024,
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"<p class='text-danger'>Erro ao conectar com a IA: {str(e)}</p>"
