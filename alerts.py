"""
Alertas de WhatsApp a partir de uma planilha de calendário editorial.

Lê um arquivo .xlsx, encontra as linhas cuja "Data de envio p/ aprovação"
é hoje e envia o "Tema / Gancho" de cada uma pelo WhatsApp usando a Green-API.

As credenciais ficam em variáveis de ambiente (arquivo .env), nunca no código.
"""

import os
import sys
import time
from datetime import datetime

import openpyxl
import requests
from dotenv import load_dotenv

load_dotenv()

CAMINHO_PLANILHA = os.getenv("CAMINHO_PLANILHA", "exemplo_calendario.xlsx")
NOME_ABA = os.getenv("NOME_ABA", "Calendário")
ID_INSTANCE = os.getenv("GREEN_API_ID_INSTANCE")
API_TOKEN = os.getenv("GREEN_API_TOKEN")
TELEFONE_DESTINO = os.getenv("TELEFONE_DESTINO")  # DDI + DDD + número, só dígitos

# Estrutura da planilha: linha 1 = título, linha 2 = cabeçalho, dados a partir da linha 3
PRIMEIRA_LINHA_DADOS = 3
COL_CANAL = 1        # coluna B
COL_TEMA = 3         # coluna D
COL_DATA_ENVIO = 5   # coluna F


def validar_configuracao() -> None:
    faltando = [
        nome
        for nome, valor in {
            "GREEN_API_ID_INSTANCE": ID_INSTANCE,
            "GREEN_API_TOKEN": API_TOKEN,
            "TELEFONE_DESTINO": TELEFONE_DESTINO,
        }.items()
        if not valor
    ]
    if faltando:
        sys.exit(f"Configuração incompleta. Preencha no .env: {', '.join(faltando)}")


def enviar_mensagem(mensagem: str) -> None:
    url = f"https://api.green-api.com/waInstance{ID_INSTANCE}/sendMessage/{API_TOKEN}"
    payload = {"chatId": f"{TELEFONE_DESTINO}@c.us", "message": mensagem}
    resposta = requests.post(url, json=payload, timeout=30)
    resposta.raise_for_status()


def buscar_pendencias_de_hoje(caminho: str, aba: str) -> list[dict]:
    wb = openpyxl.load_workbook(caminho, data_only=True)
    ws = wb[aba]
    hoje = datetime.now().date()

    pendencias = []
    for linha in ws.iter_rows(min_row=PRIMEIRA_LINHA_DADOS, values_only=True):
        tema = linha[COL_TEMA]
        data_envio = linha[COL_DATA_ENVIO]
        if not tema or not isinstance(data_envio, datetime):
            continue
        if data_envio.date() == hoje:
            pendencias.append({"canal": linha[COL_CANAL], "tema": tema})
    return pendencias


def main() -> None:
    validar_configuracao()
    pendencias = buscar_pendencias_de_hoje(CAMINHO_PLANILHA, NOME_ABA)

    for item in pendencias:
        mensagem = (
            "📌 Aprovação pendente hoje!\n\n"
            f"Canal: {item['canal']}\n"
            f"Tema / Gancho: {item['tema']}"
        )
        enviar_mensagem(mensagem)
        time.sleep(2)  # evita disparos em rajada

    print(f"{datetime.now():%d/%m/%Y %H:%M}: {len(pendencias)} alerta(s) enviado(s).")


if __name__ == "__main__":
    main()
