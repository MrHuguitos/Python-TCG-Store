from datetime import date
from TCG_Store.dbconfig import get_cursor

def cadastrar_edicao(nome: str, dt_lancamento: date) -> None:
    with get_cursor(commit=True) as cursor:
        cursor.execute("INSERT INTO edicoes (nome, dt_lancamento) VALUES (%s, %s)", (nome, dt_lancamento))

def buscar_edicao(edicao_id: int) -> bool:
    with get_cursor() as cursor:
        cursor.execute("SELECT 1 FROM edicoes WHERE id = %s", (edicao_id,))
        
        return cursor.fetchone() is not None

def listar_edicoes() -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute("SELECT id, nome, dt_lancamento FROM edicoes ORDER BY id ASC")
        
        return cursor.fetchall()

def aplicar_reajuste(edicao_id: int, valor_reajuste: float) -> None:
    with get_cursor(commit=True) as cursor:
        cursor.callproc("UpdatePriceEdition", (edicao_id, valor_reajuste))