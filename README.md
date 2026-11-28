Markdown
# 🤖 API de Orquestração de Webhooks & Chatbot (FastAPI + Async HTTPX)

API desenvolvida em Python para simular o núcleo de um motor de atendimento automatizado e mensageria. O sistema recebe eventos em tempo real via **Webhook**, identifica a intenção do usuário, realiza integrações assíncronas com APIs externas e persiste todo o histórico de conversas em banco de dados relacional para auditoria e métricas.

## 🚀 Funcionalidades Principais

- **Recebimento de Webhooks (`POST /webhook/mensagem`):** Processamento estruturado de mensagens recebidas de canais digitais (WhatsApp, Telegram, Webchat), identificando remetente, canal e conteúdo.
- **Motor de Detecção de Intenções:** Classificação automática das mensagens em fluxos específicos (`saudacao`, `consulta_cep`, `consulta_horario`, `transbordo_suporte` e `fallback`).
- **Integração Externa Assíncrona (`httpx`):** Consulta em tempo real à API pública do **ViaCEP** utilizando `httpx.AsyncClient` com tratamento de timeouts e erros de rede.
- **Auditoria e Métricas (`GET /historico` e `GET /metricas`):** Persistência completa de todas as interações em banco relacional (**SQLite + SQLAlchemy**) com filtros dinâmicos e agregação SQL (`GROUP BY`) por intenção.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **FastAPI** (Framework web assíncrono)
- **HTTPX** (Cliente HTTP assíncrono para integrações externas)
- **SQLAlchemy** (ORM e consultas agregadas SQL)
- **SQLite** (Banco de dados relacional)
- **Pydantic** (Validação de payloads de Webhook e serialização)
- **Uvicorn** (Servidor ASGI)

## 📂 Estrutura do Projeto

```text
api-webhook-chatbot-integracao/
├── app/
│   ├── database.py   # Configuração da engine e sessão do SQLite
│   ├── main.py       # Rotas de Webhook, histórico e métricas
│   ├── models.py     # Modelo relacional das interações
│   ├── schemas.py    # Schemas Pydantic de entrada e saída
│   └── services.py   # Motor de intenções e integração assíncrona (ViaCEP)
├── .gitignore
├── requirements.txt
└── README.md

## ▶️ Como Executar Localmente

Clone o repositório:

Bash
git clone https://github.com/dlorodrigues/api-webhook-chatbot-integracao
cd api-webhook-chatbot-integracao
Crie e ative o ambiente virtual:

Bash
python -m venv venv
source venv/Scripts/activate  # No Windows (Git Bash)
Instale as dependências:

Bash
pip install -r requirements.txt
Inicie o servidor:

Bash
uvicorn app.main:app --reload
Teste via Swagger UI:
Acesse http://127.0.0.1:8000/docs e envie um payload no endpoint POST /webhook/mensagem com textos como "olá", "cep 30130010" ou "suporte".