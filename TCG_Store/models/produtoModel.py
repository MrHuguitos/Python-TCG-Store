from TCG_Store.dbconfig import get_cursor

def cadastrar_produto(
    nome: str, 
    raridade: str | None, 
    valor_unitario: float, 
    estoque: int, 
    id_categoria: int, 
    id_edicao: int
) -> None:
    with get_cursor(commit=True) as cursor:
        cursor.execute("INSERT INTO produtos (nome, raridade, valor_unitario, estoque, id_categoria, id_edicao) VALUES (%s, %s, %s, %s, %s, %s)", (
            nome, 
            raridade, 
            valor_unitario, 
            estoque, 
            id_categoria, 
            id_edicao
        ))

def buscar_produto(produto_id: int) -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute("SELECT nome, valor_unitario, estoque FROM produtos WHERE id = %s", (produto_id,))
        
        return cursor.fetchone()

def listar_produtos() -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute("SELECT p.id, p.nome, p.raridade, p.valor_unitario, p.estoque, c.nome AS categoria, e.nome AS edicao FROM produtos p INNER JOIN categorias c ON p.id_categoria = c.id INNER JOIN edicoes e ON p.id_edicao = e.id ORDER BY p.id ASC")

        return cursor.fetchall()

def atualizar_produto(produto_id: int, valor_unitario: float | None = None, estoque: int | None = None) -> None:
    campos = []
    valores = []

    if valor_unitario is not None:
        campos.append("valor_unitario = %s")
        valores.append(valor_unitario)
    if estoque is not None:
        campos.append("estoque = %s")
        valores.append(estoque)

    valores.append(produto_id)

    with get_cursor(commit=True) as cursor:
        cursor.execute(f"UPDATE produtos SET {', '.join(campos)} WHERE id = %s", tuple(valores))

def buscar_por_raridade_preco(raridade: str, valor_maximo: float) -> list[dict]:
    with get_cursor() as cursor:
        cursor.callproc("GetRarityByPrice", (raridade, valor_maximo))
        
        result = next(cursor.stored_results())
        return result.fetchall()