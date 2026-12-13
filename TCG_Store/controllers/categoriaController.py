import mysql.connector
from TCG_Store.controllers.helpers import exibir_erro_bd
from TCG_Store.models.categoriaModel import cadastrar_categoria, listar_categorias

def categoria_controller() -> None:
    nome = input("Nome da Categoria: ").strip()

    if not nome or len(nome) > 50:
        print(">>> O nome da categoria deve ter entre 1 e 50 caracteres.\n")
        return

    try:
        cadastrar_categoria(nome)
        print(">>> Categoria cadastrada com sucesso!\n")
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "cadastrar categoria")

def listar_categorias_controller() -> None:
    try:
        categorias = listar_categorias()
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "listar categorias")
        return

    if not categorias:
        print(">>> Nenhuma categoria cadastrada.\n")
        return

    print("ID  | Nome")
    print("-" * 35)

    for cat in categorias:
        print(f"{cat['id']:<3} | {cat['nome']}")
    
    print("-" * 35)