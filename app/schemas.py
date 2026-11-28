from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class WebhookMensagemInput(BaseModel):
    remetente: str = Field(..., example="5531999998888", description="Identificador ou telefone do usuário")
    canal: Optional[str] = Field("whatsapp", example="whatsapp", description="Canal de origem da mensagem")
    texto: str = Field(..., example="consultar cep 30130010", description="Conteúdo da mensagem enviada pelo usuário")

class WebhookRespostaOutput(BaseModel):
    status: str
    remetente: str
    canal: str
    intencao_detectada: str
    resposta_bot: str

class InteracaoHistorico(BaseModel):
    id: int
    remetente: str
    canal: str
    mensagem_recebida: str
    intencao_detectada: str
    resposta_enviada: str
    criado_em: datetime

    class Config:
        from_attributes = True