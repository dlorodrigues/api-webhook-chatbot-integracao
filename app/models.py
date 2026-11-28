from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone
from app.database import Base

class InteracaoModel(Base):
    __tablename__ = "interacoes"

    id = Column(Integer, primary_key=True, index=True)
    remetente = Column(String, index=True)  # Ex: telefone ou ID do usuário
    canal = Column(String, default="whatsapp")  # Ex: whatsapp, telegram, webchat
    mensagem_recebida = Column(String)
    intencao_detectada = Column(String)
    resposta_enviada = Column(String)
    criado_em = Column(DateTime, default=lambda: datetime.now(timezone.utc))