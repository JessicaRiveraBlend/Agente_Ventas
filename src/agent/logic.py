def interpret_question(question: str):
    q = question.lower()

    sedes = ["bogotá", "medellín", "cali", "barranquilla"]

    # 📊 GRÁFICO: ventas por vendedor
    if ("gráfico" in q or "grafica" in q) and "vendedor" in q:
        return {
            "sql": """
                SELECT vendedor, SUM(cantidad * precio) AS total_ventas
                FROM ventas
                GROUP BY vendedor
            """,
            "action": "chart",
            "title": "Ventas por vendedor"
        }

    # 📋 TOP 5 productos por sede
    if "top" in q and "producto" in q:
        for sede in sedes:
            if sede in q:
                return {
                    "sql": f"""
                        SELECT producto, SUM(cantidad) AS total
                        FROM ventas
                        WHERE sede = '{sede.title()}'
                        GROUP BY producto
                        ORDER BY total DESC
                        LIMIT 5
                    """,
                    "action": "table"
                }

    # 🏆 Mejor vendedor por sede (DINÁMICO)
    if "vendedor" in q and "venta" in q:
        for sede in sedes:
            if sede in q:
                return {
                    "sql": f"""
                        SELECT vendedor, SUM(cantidad * precio) AS total_ventas
                        FROM ventas
                        WHERE sede = '{sede.title()}'
                        GROUP BY vendedor
                        ORDER BY total_ventas DESC
                        LIMIT 1
                    """,
                    "action": "text",
                    "sede": sede.title()
                }
    # 💾 CSV ventas por vendedor
    if "guarda" in q and "vendedor" in q:
        return {
            "sql": """
                SELECT vendedor, SUM(cantidad * precio) AS total_ventas
                FROM ventas
                GROUP BY vendedor
            """,
            "action": "csv",
            "filename": "ventas_por_vendedor.csv"
        }

    return None
