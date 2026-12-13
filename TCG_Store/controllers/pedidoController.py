from controllers.helpers import hash_cpf, ler_int, exibir_erro_bd
from models.pedidoModel import buscar_pedido, cadastrar_pedido, listar_pedidos, atualizar_pedido
from models.clienteModel import buscar_cliente
import mysql
import uuid

def pedido_controller() -> None:
    cpf = input("CPF do cliente (apenas números): ").strip()
    cpf = "".join(filter(str.isdigit, cpf))

    if len(cpf) != 11:
        print(">>> CPF inválido. Deve conter exatamente 11 dígitos.\n")
        return

    itens = []
    print("\n--- Adicionar Itens ao Pedido ---")

    while True:
        id_produto = ler_int("ID do Produto (ou 0 para finalizar): ")

        if id_produto is None:
            print(">>> ID do produto inválido. Digite um número inteiro.\n")
            continue

        if id_produto == 0:
            break

        quantidade = ler_int("Quantidade: ")

        if (quantidade is None) or (quantidade <= 0):
            print(">>> A quantidade deve ser um número inteiro maior que zero.\n")
            continue

        item_existente = next((item for item in itens if item["id_produto"] == id_produto), None)

        if item_existente:
            item_existente["quantidade"] += quantidade
            print(f">>> Quantidade atualizada para {item_existente['quantidade']}x no carrinho.\n")
        else:
            itens.append({"id_produto": id_produto, "quantidade": quantidade})
            print(">>> Item adicionado ao carrinho!\n")

    if not itens:
        print(">>> Pedido cancelado: nenhum item foi adicionado.\n")
        return

    pedido_id = f"PED-{uuid.uuid4().hex[:8].upper()}"
    cpf_hash = hash_cpf(cpf)

    try:
        cadastrar_pedido(pedido_id, cpf_hash, itens)
        print(f">>> Pedido {pedido_id} cadastrado com sucesso!\n")
    except ValueError as err:
        print(f">>> Erro de validação: {err}\n")
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "cadastrar pedido")

def listar_pedidos_controller(status: str | None = None) -> None:
    cpf = input("CPF (Somente números): ")
    cpf = "".join(filter(str.isdigit, cpf))

    cpf_hash = hash_cpf(cpf)

    try:
        if not buscar_cliente(cpf_hash):
            print(">>> Cliente não encontrado.\n")
            return

        pedidos = listar_pedidos(cpf_hash, status) if status is not None else listar_pedidos(cpf_hash)
    except mysql.connector.Error as err:
        print(f">>> Erro no banco de dados: {err}\n")
        return

    if not pedidos:
        print(">>> Nenhum pedido registrado.\n")
        return

    print("ID | Data | Status | Total")
    print("-" * 70)

    for pdd in pedidos:
        print(f"{pdd['id']:<3} | {pdd['data']} | {pdd['status']} | {pdd['total']}")
    
    print("-" * 70)
    print()

def pagar_pedido_controller() -> None:
    listar_pedidos_controller('Pendente')

    id_pedido = input("ID do pedido: ").strip()

    try:
        if not buscar_pedido(id_pedido):
            print(">>> Pedido não encontrado.\n")
            return

        print(">>> Compra paga" if atualizar_pedido(id_pedido) else ">>> Pedido não foi atualizado")
        print()
    except mysql.connector.Error as err:
        print(f">>> Erro no banco de dados: {err}\n")