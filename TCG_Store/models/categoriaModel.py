from TCG_Store.dbconfig import get_cursor

def cadastrar_categoria(nome: str) -> None:
    with get_cursor(commit=True) as cursor:
        cursor.execute("INSERT INTO categorias (nome) VALUES (%s)", (nome,))

def buscar_categoria(categoria_id: int) -> bool:
    with get_cursor() as cursor:
        cursor.execute("SELECT 1 FROM categorias WHERE id = %s", (categoria_id,))
        
        return cursor.fetchone() is not None

def listar_categorias() -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute("SELECT id, nome FROM categorias ORDER BY id ASC")
        
        return cursor.fetchall()