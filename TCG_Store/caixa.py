from controllers.pedidoController import pedido_controller, listar_pedidos_controller, pagar_pedido_controller
from controllers.clienteController import cliente_controller
from controllers.helpers import ler_int

def _menu_clientes() -> None:
    print("----------- Clientes -----------")
    print("[1] Cadastrar")
    print("[2] Voltar")

    opcao = ler_int("? ")
    if opcao == 1:
        cliente_controller()
    elif opcao == 2:
        print("Voltando...\n")
    elif opcao is not None:
        print(">>> Operação inválida.\n")

def _menu_pedidos() -> None:
    print("----------- Pedidos -----------")
    print("[1] Criar pedido")
    print("[2] Listar todos")
    print("[3] Pagar pedido")
    print("[4] Voltar")

    opcao = ler_int("? ")
    if opcao == 1:
        pedido_controller()
    elif opcao == 2:
        listar_pedidos_controller()
    elif opcao == 3:
        pagar_pedido_controller()
    elif opcao == 4:
        print("Voltando...\n")
    elif opcao is not None:
        print(">>> Operação inválida.\n")

def main() -> None:
    while True:
        print("----------- Caixa -----------")
        print("[1] Clientes")
        print("[2] Pedidos")
        print("[3] Encerrar")

        opcao = ler_int("? ")
        
        if opcao is None:
            continue

        if opcao == 1:
            _menu_clientes()
        elif opcao == 2:
            _menu_pedidos()
        elif opcao == 3:
            print("Encerrando...\n")
            break
        else:
            print(">>> Operação inválida.\n")

if __name__ == "__main__":
    main()