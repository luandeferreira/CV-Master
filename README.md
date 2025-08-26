# CV Master Backend

Sistema backend para geração inteligente de currículos usando FastAPI e IA.

## 🚀 Funcionalidades

- **API REST** para gerenciamento de perfis de usuário
- **Geração automática de currículos** personalizados usando IA
- **Exportação em PDF** com formatação profissional
- **Integração com Google Drive** (simulada)
- **Estratégias de geração**: Honesta ou Estratégica/Upskilling

## 📋 Pré-requisitos

- Python 3.11+
- pip (gerenciador de pacotes Python)

## 🔧 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/luandeferreira/CV-Master.git
cd CV-Master
```

2. Crie um ambiente virtual:
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Configure as variáveis de ambiente:
```bash
cp .env.example .env
# Edite o arquivo .env com sua chave da API
```

## 🏃‍♂️ Como executar

1. **Inicie o servidor**:
```bash
uvicorn app.main:app --reload
```

2. **Acesse a documentação da API**:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

3. **Execute o teste interativo**:
```bash
python test_api.py
```

## 📊 Endpoints da API

- `POST /profile/{user_id}` - Criar/atualizar perfil do usuário
- `GET /profile/{user_id}` - Obter perfil do usuário  
- `POST /resume/generate` - Gerar currículo personalizado


## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para detalhes.