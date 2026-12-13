from TCG_Store.dbconfig import get_cursor
from datetime import date

def cadastrar_cliente(
    id_uuid: str, 
    nome: str, 
    cpf_hash: str, 
    email: str, 
    senha_hash: str, 
    estado: str | None, 
    cidade: str | None, 
    rua: str | None, 
    numero: str | None, 
    dt_nascimento: date
) -> None:
    with get_cursor(commit=True) as cursor:
        cursor.execute("INSERT INTO clientes VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)", (
            id_uuid, 
            nome, 
            cpf_hash, 
            email, 
            senha_hash, 
            estado, 
            cidade, 
            rua, 
            numero, 
            dt_nascimento, 
            date.today()
        ))

def buscar_cliente(cpf_hash: str, email: str | None = None) -> bool:
    campos = []
    valores = []

    campos.append("cpf_hash = %s")
    valores.append(cpf_hash)

    if email is not None:
        campos.append("email = %s")
        valores.append(email)

    with get_cursor(commit=True) as cursor:
        cursor.execute(f"SELECT nome FROM clientes WHERE {' OR '.join(campos)}", tuple(valores))
            
        return cursor.fetchone() is not None