import mysql.connector
from TCG_Store.controllers.helpers import exibir_erro_bd, ler_data
from TCG_Store.models.relatorioModel import buscar_dados


def exibir_relatorio() -> None:
    dt_inicio = ler_data("Data de início da busca (DD/MM/AAAA): ")
    
    if dt_inicio is None:
        print(">>> A data não pode ficar em branco.\n")
        return

    dt_fim = ler_data("Data de fim da busca (DD/MM/AAAA): ")
    
    if dt_fim is None:
        print(">>> A data não pode ficar em branco.\n")
        return

    if dt_inicio > dt_fim:
        print(">>> A data de início não pode ser posterior à data de fim.\n")
        return

    try:
        dados = buscar_dados(dt_inicio, dt_fim)
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "gerar relatório")
        return

    if not dados:
        print(">>> Nenhuma venda confirmada encontrada no período informado.\n")
        return

    print("Categoria | Total Faturado | Vendidos | Preço Médio")
    print("-" * 65)

    for linha in dados:
        print(f"{linha['categoria']} | R$ {linha['total_gasto']:.2f} | {linha['total_vendidos']} | R$ {linha['media_valor']:.2f}")
    
    print("-" * 65)