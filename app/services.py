import re
import httpx
from typing import Tuple

async def consultar_viacep(cep: str) -> str:
    """Faz uma requisição assíncrona real para a API do ViaCEP."""
    url = f"https://viacep.com.br/ws/{cep}/json/"
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            resposta = await client.get(url)
            if resposta.status_code != 200:
                return "Não consegui consultar o CEP no momento. Tente novamente mais tarde."
            
            dados = resposta.json()
            if "erro" in dados:
                return f"O CEP {cep} não foi encontrado na base dos Correios."
            
            logradouro = dados.get("logradouro", "Logradouro não informado")
            bairro = dados.get("bairro", "Bairro não informado")
            cidade = dados.get("localidade", "")
            uf = dados.get("uf", "")
            return f"📍 Endereço encontrado para {cep}: {logradouro}, {bairro} - {cidade}/{uf}."
            
    except httpx.RequestError:
        return "Erro de conexão ao tentar consultar o serviço externo de CEP."

async def processar_mensagem_webhook(texto: str) -> Tuple[str, str]:
    """
    Analisa a intenção do usuário e retorna uma tupla:
    (intencao_detectada, resposta_do_bot)
    """
    texto_limpo = texto.strip().lower()

    # 1. Intenção: Consulta de CEP (procura uma sequência de 8 dígitos)
    if "cep" in texto_limpo or re.search(r"\b\d{8}\b", texto_limpo.replace("-", "")):
        numeros = re.findall(r"\d{8}", texto_limpo.replace("-", ""))
        if numeros:
            resposta = await consultar_viacep(numeros[0])
            return ("consulta_cep", resposta)
        return ("consulta_cep_invalido", "Por favor, informe um CEP válido com 8 números. Ex: cep 30130010")

    # 2. Intenção: Saudação / Menu Inicial
    saudacoes = ["oi", "ola", "olá", "bom dia", "boa tarde", "boa noite", "menu", "inicio"]
    if any(palavra in texto_limpo for palavra in saudacoes):
        resposta = (
            "Olá! 🤖 Bem-vindo ao nosso atendimento automatizado.\n"
            "Como posso ajudar hoje?\n"
            "• Digite 'cep XXXXXXXX' para consultar um endereço em tempo real.\n"
            "• Digite 'horario' para ver nosso horário de funcionamento.\n"
            "• Digite 'suporte' para falar com um especialista."
        )
        return ("saudacao", resposta)

    # 3. Intenção: Horário de Atendimento
    if "horario" in texto_limpo or "horário" in texto_limpo or "funcionamento" in texto_limpo:
        return (
            "consulta_horario",
            "⏰ Nosso atendimento humano funciona de segunda a sexta, das 08h às 18h. O assistente virtual opera 24/7!"
        )

    # 4. Intenção: Transbordo para Suporte Humano
    if "suporte" in texto_limpo or "atendente" in texto_limpo or "ajuda" in texto_limpo:
        return (
            "transbordo_suporte",
            "👨‍💻 Entendido! Estou transferindo sua conversa para a fila de atendimento especializado. Em instantes alguém falará com você."
        )

    # 5. Fallback (Intenção não reconhecida)
    return (
        "fallback",
        "Desculpe, não entendi sua solicitação. 🤔 Digite 'menu' para ver as opções disponíveis ou 'cep 30130010' para testar uma consulta."
    )