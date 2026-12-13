import mysql.connector
from controllers.categoriaController import listar_categorias_controller
from controllers.edicaoController import listar_edicoes_controller
from controllers.helpers import RARIDADES_VALIDAS, exibir_erro_bd, ler_float, ler_int
from models.categoriaModel import buscar_categoria
from models.edicaoModel import buscar_edicao
from models.produtoModel import atualizar_produto, buscar_por_raridade_preco, buscar_produto, cadastrar_produto, listar_produtos

def _ler_raridade() -> str | None:
    raridade = input(f"Raridade ({'/'.join(RARIDADES_VALIDAS)}): ").strip().upper()

    if raridade not in RARIDADES_VALIDAS:
        print(">>> Raridade incorreta ou inexistente.\n")      
        return None

    return raridade

def produto_controller() -> None:
    nome = input("Nome: ").strip()

    if not nome or len(nome) > 50:
        print(">>> O nome do produto deve ter entre 1 e 50 caracteres.\n")
        return

    raridade = _ler_raridade()

    if raridade is None:
        return

    valor_unitario = ler_float("Valor Unitário (R$): ")
    
    if (valor_unitario is None) or (valor_unitario <= 0.00):
        print(">>> O valor unitário deve ser válido e maior que 0.00.\n")
        return

    estoque = ler_int("Quantidade em estoque: ")
    
    if (estoque is None) or (estoque <= 0):
        print(">>> O estoque inicial deve ser válido e maior que 0.\n")
        return

    print("\nCategorias disponíveis:")
    listar_categorias_controller()

    id_categoria = ler_int("ID da Categoria: ")
    
    try:
        if (id_categoria is None) or (not buscar_categoria(id_categoria)):
            print(">>> ID inválido ou a categoria informada não existe.\n")
            return
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "cadastrar produto")
        return

    print("Edições disponíveis:")
    listar_edicoes_controller()

    id_edicao = ler_int("ID da Edição: ")
    
    try:
        if (id_edicao is None) or (not buscar_edicao(id_edicao)):
            print(">>> ID inválido ou a edição informada não existe.\n")
            return
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "cadastrar produto")
        return

    try:
        cadastrar_produto(nome, raridade, round(valor_unitario, 2), estoque, id_categoria, id_edicao)
        print(">>> Produto cadastrado com sucesso!\n")
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "cadastrar produto")

def listar_produtos_controller() -> None:
    try:
        produtos = listar_produtos()
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "listar produtos")
        return

    if not produtos:
        print(">>> Nenhum produto cadastrado.\n")
        return

    print("ID  | Produto | Raridade | Valor (R$) | Estoque | Categoria | Edição")
    print("-" * 80)

    for prod in produtos:
        print(f"{prod['id']:<3} | {prod['nome']} | {prod['raridade'] or '-'} | R$ {prod['valor_unitario']:.2f} | {prod['estoque']} | {prod['categoria']} | {prod['edicao']}")
    
    print("-" * 80)
    print()

def atualizar_produto_controller() -> None:
    produto_id = ler_int("ID do Produto para atualizar: ")
    
    try:
        produto = buscar_produto(produto_id)

        if (produto_id is None) or (len(produto) == 0):
            print(">>> ID inválido ou o produto informado não existe.\n")
            return

        print("Produto | Preço (R$) | Estoque")
        print("-" * 35)
        print(f"{produto['nome']} | R$ {produto['valor_unitario']:.2f} | {produto['estoque']}")
        print("-" * 35)
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "atualizar produto")
        return

    novo_valor = ler_float("Novo valor unitário em R$ (Enter para manter): ")
    
    if (novo_valor is not None) and (novo_valor <= 0):
        print(">>> Novo valor unitário deve ser maior que 0.00.\n")
        return

    novo_estoque = ler_int("Novo estoque (Enter para manter): ")
    
    if (novo_estoque is not None) and (novo_estoque < 0):
        print(">>> Estoque inválido.\n")
        return

    if (novo_valor is None) and (novo_estoque is None):
        print(">>> Nenhuma alteração informada.\n")
        return

    try:
        atualizar_produto(produto_id, valor_unitario=round(novo_valor, 2) if novo_valor is not None else None, estoque=novo_estoque)
        print(">>> Produto atualizado com sucesso!\n")
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "atualizar produto")

def buscar_produtos_raridade_controller() -> None:
    raridade = _ler_raridade()

    if raridade is None:
        return

    valor_maximo = ler_float("Valor máximo (R$): ")

    if (valor_maximo is None) or (valor_maximo <= 0.00):
        print(">>> O valor máximo deve ser válido e maior que 0.00\n")
        return

    try:
        produtos = buscar_por_raridade_preco(raridade, round(valor_maximo, 2))
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "consultar produtos por raridade")
        return

    if not produtos:
        print(">>> Nenhum produto encontrado com esses filtros.\n")
        return

    print("Produto | Raridade | Preço (R$) | Estoque | Edição")
    print("-" * 70)
    
    for prod in produtos:
        print(f"{prod['produto']} | {prod['raridade']} | R$ {prod['preco']:.2f} | {prod['estoque']} | {prod['edicao']}")

    print("-" * 70)
    print()