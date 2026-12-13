import mysql.connector
from controllers.helpers import exibir_erro_bd, ler_data, ler_float, ler_int
from models.edicaoModel import (aplicar_reajuste, buscar_edicao, cadastrar_edicao, listar_edicoes)

def edicao_controller() -> None:
    nome = input("Nome da Edição: ").strip()

    if not nome or len(nome) > 50:
        print(">>> O nome da edição deve ter entre 1 e 50 caracteres.\n")
        return

    dt_lancamento = ler_data("Data de lançamento (DD/MM/AAAA): ")
    
    if dt_lancamento is None:
        print(">>> A data não pode ficar em branco.\n")
        return

    try:
        cadastrar_edicao(nome, dt_lancamento)
        print(">>> Edição cadastrada com sucesso!\n")
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "cadastrar edição")

def listar_edicoes_controller() -> bool:
    try:
        edicoes = listar_edicoes()
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "listar edições")
        return

    if not edicoes:
        print(">>> Nenhuma edição cadastrada.\n")
        return False

    print("ID  | Lançamento | Nome")
    print("-" * 55)

    for ed in edicoes:
        print(f"{ed['id']:<3} | {ed['dt_lancamento']} | {ed['nome']}")
    
    print("-" * 55)
    print()
    return True

def edicao_reajuste() -> None:
    if not listar_edicoes_controller():
        return

    id_edicao = ler_int("ID da Edição: ")
    
    if id_edicao is None:
        return

    reajuste = ler_float("Percentual de reajuste (ex.: 10 ou -15.5): ")

    if reajuste is None:
        return

    reajuste = round(reajuste, 1)

    if reajuste <= -100.0 or reajuste > 9999.9:
        print(">>> O percentual deve ser maior que -100.0% e no máximo 9999.9%.\n")
        return

    try:
        if not buscar_edicao(id_edicao):
            print(">>> A edição precisa existir para ser reajustada.\n")
            return

        aplicar_reajuste(id_edicao, reajuste)
        print(">>> Edição reajustada com sucesso!\n")
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "reajustar edição")