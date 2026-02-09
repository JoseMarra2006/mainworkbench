# Sistema de Controle de Manutenção de Equipamentos de Bancada - SENAI

Este sistema foi desenvolvido para gerenciar a manutenção e calibração de instrumentos de medição em laboratórios de eletrônica, seguindo o padrão MVC e utilizando tecnologias modernas.

## 🚀 Funcionalidades

- **Autenticação Diferenciada**: Perfis para Alunos e Professores.
- **Painel Visual**: Status em tempo real da saúde de cada bancada (Cores: Verde, Amarelo, Vermelho).
- **Gestão de Equipamentos**: Cadastro completo com marca, código e localização (Acesso Professor).
- **Registro de Manutenção**: Histórico detalhado de reparos, custos e técnicos (Acesso Aluno/Professor).
- **Módulo de IA**: Análise preditiva utilizando a API do Groq (Llama 3) para sugerir falhas prováveis (Acesso Professor).
- **Gestão de Usuários**: Visualização de alunos cadastrados (Acesso Professor).

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.11 + Flask
- **Banco de Dados**: SQLite 3 (SQLAlchemy ORM)
- **Frontend**: HTML5, CSS3 (Bootstrap 5), JavaScript
- **IA**: Groq API (Modelo Llama 3)
- **Padrão de Projeto**: MVC (Model-View-Controller)

## 📋 Como Executar

1. **Instalar Dependências**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configurar Variáveis de Ambiente**:
   - Renomeie `.env.example` para `.env`
   - Adicione sua `GROQ_API_KEY` no arquivo `.env`

3. **Inicializar o Banco de Dados (Seed)**:
   ```bash
   python seed.py
   ```

4. **Rodar a Aplicação**:
   ```bash
   python run.py
   ```

## 🔐 Credenciais de Acesso (Seed)

- **Professor**:
  - Usuário: `professor_senai`
  - Senha: `senai123`

- **Aluno de Teste**:
  - Usuário: `aluno_teste`
  - Senha: `aluno123`

---
*Desenvolvido para fins educacionais - SENAI.*
