from datetime import date, datetime
import mysql.connector
import hashlib
import hmac
import os

RARIDADES_VALIDAS = ("CO", "RA", "SR", "UR", "SC", "NA")

def hash_cpf(cpf) -> str:
    chave = os.environ["CHAVE-SECRETA"].encode()

    return hmac.new(chave, cpf.encode(), hashlib.sha256).hexdigest()

def ler_int(prompt: str) -> int | None:
    bruto = input(prompt).strip()

    try:
        return int(bruto)
    except ValueError:
        return None

def ler_float(prompt: str) -> float | None:
    bruto = input(prompt).strip().replace(",", ".")

    try:
        return float(bruto)
    except ValueError:
        return None

def ler_data(prompt: str) -> date | None:
    bruto = input(prompt).strip()

    if not bruto:
        return None

    try:
        return datetime.strptime(bruto, "%d/%m/%Y").date()
    except ValueError:
        print(">>> Data inválida. Use o formato DD/MM/AAAA.\n")
        return None

def exibir_erro_bd(err: mysql.connector.Error, contexto: str) -> None:
    errno = getattr(err, "errno", None)
    
    if errno == 1062:
        print(f">>> Já existe um registro com esses dados ao {contexto}.\n")
    elif errno in (1451, 1452):
        print(f">>> Referência de ID inválida ou em uso ao {contexto}.\n")
    elif errno == 3819:
        print(f">>> Valores violam regra de validação do banco ao {contexto}: {err.msg}\n")
    elif errno == 1644:
        print(f">>> Compra bloqueada pelo banco: {err.msg}\n")
    else:
        print(f">>> Erro no banco de dados ao {contexto}: {err}\n")