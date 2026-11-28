from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional

from app import models, schemas, services
from app.database import engine, get_db

# Cria as tabelas no banco SQLite automaticamente
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Orquestração de Webhooks & Chatbot",
    description="API assíncrona para recebimento de webhooks de mensageria, detecção de intenções, integração com APIs externas e auditoria de histórico.",
    version="1.0.0"
)

@app.post("/webhook/mensagem", response_model=schemas.WebhookRespostaOutput, tags=["Webhook"])
async def receber_webhook_mensagem(
    payload: schemas.WebhookMensagemInput,
    db: Session = Depends(get_db)
):
    """
    Recebe uma mensagem via Webhook, processa a intenção de forma assíncrona,
    salva o log completo no banco de dados e devolve a resposta do bot.
    """
    intencao, resposta_bot = await services.processar_mensagem_webhook(payload.texto)

    nova_interacao = models.InteracaoModel(
        remetente=payload.remetente,
        canal=payload.canal or "whatsapp",
        mensagem_recebida=payload.texto,
        intencao_detectada=intencao,
        resposta_enviada=resposta_bot
    )
    db.add(nova_interacao)
    db.commit()
    db.refresh(nova_interacao)

    return schemas.WebhookRespostaOutput(
        status="processado",
        remetente=nova_interacao.remetente,
        canal=nova_interacao.canal,
        intencao_detectada=nova_interacao.intencao_detectada,
        resposta_bot=nova_interacao.resposta_enviada
    )

@app.get("/historico", response_model=List[schemas.InteracaoHistorico], tags=["Auditoria & Dados"])
def listar_historico_conversas(
    remetente: Optional[str] = Query(None, description="Filtrar pelo número/ID do remetente"),
    intencao: Optional[str] = Query(None, description="Filtrar pela intenção detectada"),
    db: Session = Depends(get_db)
):
    """Consulta o histórico de interações salvas no banco relacional."""
    query = db.query(models.InteracaoModel)
    
    if remetente:
        query = query.filter(models.InteracaoModel.remetente == remetente)
    if intencao:
        query = query.filter(models.InteracaoModel.intencao_detectada == intencao)
        
    return query.order_by(models.InteracaoModel.id.desc()).all()

@app.get("/metricas", tags=["Auditoria & Dados"])
def obter_metricas_atendimento(db: Session = Depends(get_db)):
    """Retorna o total de interações agrupadas por intenção detectada."""
    resultados = (
        db.query(
            models.InteracaoModel.intencao_detectada,
            func.count(models.InteracaoModel.id).label("total")
        )
        .group_by(models.InteracaoModel.intencao_detectada)
        .all()
    )
    return {
        "total_geral": sum(r.total for r in resultados),
        "por_intencao": {r.intencao_detectada: r.total for r in resultados}
    }