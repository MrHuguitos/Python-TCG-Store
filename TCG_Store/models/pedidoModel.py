from dbconfig import get_cursor
from datetime import date

def cadastrar_pedido(pedido_id: str, cliente_cpf: str, itens: list[dict]) -> None:
    with get_cursor(commit=True) as cursor:
        cursor.execute("SELECT id FROM clientes WHERE cpf_hash = %s", (cliente_cpf,))
        cliente = cursor.fetchone()

        if not cliente:
            raise ValueError("Cliente não encontrado para o CPF informado.")

        cursor.execute("INSERT INTO pedidos VALUES (%s, %s, %s, %s)", (pedido_id, date.today(), "Pendente", cliente["id"]))

        for item in itens:
            id_produto = item["id_produto"]
            qtd = item["quantidade"]
            
            cursor.execute("SELECT valor_unitario FROM produtos WHERE id = %s", (id_produto,))
            
            produto = cursor.fetchone()

            if not produto:
                raise ValueError(f"Produto ID {id_produto} não encontrado no catálogo.")

            cursor.execute("INSERT INTO itens_pedido (id_pedido, id_produto, quantidade, valor_unitario) VALUES (%s, %s, %s, %s)", (pedido_id, id_produto, qtd, produto["valor_unitario"]))

def buscar_pedido(pedido_id) -> bool:
    with get_cursor(commit=True) as cursor:
        cursor.execute("SELECT 1 FROM pedidos WHERE id = %s", (pedido_id,))
            
        return cursor.fetchone() is not None

def listar_pedidos(cpf_cliente: str, status: str | None = None) -> list[dict]:
    campos = []
    valores = []
    campos.append("clientes.cpf_hash = %s")
    valores.append(cpf_cliente)
    
    if status is not None:
        campos.append("pedidos.status = %s")
        valores.append(status)

    with get_cursor() as cursor:
        cursor.execute(f"SELECT pedidos.id, pedidos.dt_pedido AS data, pedidos.status, sumOrderById(pedidos.id) AS total FROM pedidos INNER JOIN clientes ON clientes.id = pedidos.id_cliente WHERE {' AND '.join(campos)}", tuple(valores))
        
        return cursor.fetchall()

def atualizar_pedido(id_pedido: str) -> bool:
    with get_cursor(commit=True) as cursor:
        cursor.execute("UPDATE pedidos SET status = 'Pago' WHERE id = %s", (id_pedido,))
        
        return cursor.rowcount > 0