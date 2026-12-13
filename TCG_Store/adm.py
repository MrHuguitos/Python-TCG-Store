from TCG_Store.controllers.categoriaController import categoria_controller, listar_categorias_controller
from TCG_Store.controllers.produtoController import atualizar_produto_controller, buscar_produtos_raridade_controller,listar_produtos_controller, produto_controller
from TCG_Store.controllers.edicaoController import edicao_controller, edicao_reajuste, listar_edicoes_controller
from TCG_Store.controllers.relatorioController import exibir_relatorio
from TCG_Store.controllers.helpers import ler_int

def _menu_produtos() -> None:
    print("----------- Produtos -----------")
    print("[1] Cadastrar")
    print("[2] Listar todos")
    print("[3] Atualizar valor / estoque")
    print("[4] Buscar por raridade e preço máximo")
    print("[5] Voltar")

    opcao = ler_int("? ")
    if opcao == 1:
        produto_controller()
    elif opcao == 2:
        listar_produtos_controller()
    elif opcao == 3:
        atualizar_produto_controller()
    elif opcao == 4:
        buscar_produtos_raridade_controller()
    elif opcao == 5:
        print("Voltando...\n")
    elif opcao is not None:
        print(">>> Operação inválida.\n")

def _menu_categorias() -> None:
    print("----------- Categorias -----------")
    print("[1] Cadastrar")
    print("[2] Listar todas")
    print("[3] Voltar")

    opcao = ler_int("? ")
    if opcao == 1:
        categoria_controller()
    elif opcao == 2:
        listar_categorias_controller()
    elif opcao == 3:
        print("Voltando...\n")
    elif opcao is not None:
        print(">>> Operação inválida.\n")

def _menu_edicoes() -> None:
    print("----------- Edições -----------")
    print("[1] Cadastrar")
    print("[2] Listar todas")
    print("[3] Reajustar Valor")
    print("[4] Voltar")

    opcao = ler_int("? ")
    if opcao == 1:
        edicao_controller()
    elif opcao == 2:
        listar_edicoes_controller()
    elif opcao == 3:
        edicao_reajuste()
    elif opcao == 4:
        print("Voltando...\n")
    elif opcao is not None:
        print(">>> Operação inválida.\n")

def main() -> None:
    while True:
        print("----------- Area Administrativa -----------")
        print("[1] Produtos")
        print("[2] Categorias")
        print("[3] Edições")
        print("[4] Relatório de vendas")
        print("[5] Encerrar")

        opcao = ler_int("? ")
        
        if opcao is None:
            continue

        if opcao == 1:
            _menu_produtos()
        elif opcao == 2:
            _menu_categorias()
        elif opcao == 3:
            _menu_edicoes()
        elif opcao == 4:
            print("----------- Relatório de vendas -----------")
            exibir_relatorio()
        elif opcao == 5:
            print("Encerrando...\n")
            break
        else:
            print(">>> Operação inválida.\n")

if __name__ == "__main__":
    main()