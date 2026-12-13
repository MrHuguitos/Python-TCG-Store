from datetime import date
from TCG_Store.dbconfig import get_cursor

def buscar_dados(dt_inicio: date, dt_fim: date) -> list[dict]:
    with get_cursor() as cursor:
        cursor.callproc("ReportByPeriod", (dt_inicio, dt_fim))

        result = next(cursor.stored_results())
        return result.fetchall()