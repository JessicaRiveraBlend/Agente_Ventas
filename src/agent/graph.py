import pandas as pd
from agent.logic import interpret_question
from connectors.sql_mcp import get_sql_connector
from actions.charts import bar_chart
from actions.export import to_csv

# Conexión a la base de datos
db = get_sql_connector("data/ventas.db")


def agent_graph(user_input: str):
    intent = interpret_question(user_input)

    if intent is None:
        return "❌ No entendí la consulta"

    sql = intent["sql"]
    action = intent["action"]

    # Ejecutar SQL
    df = pd.read_sql(sql, db._engine)

    # 📋 Tabla
    if action == "table":
        return df

    # 💾 Exportar CSV
    if action == "csv":
        filename = intent.get("filename", "resultado.csv")
        return to_csv(df, filename)

    # 🏆 Respuesta textual
    if action == "text":
        if df.empty:
            return "No hay datos para esa consulta"

        row = df.iloc[0]
        sede = intent.get("sede", "la sede consultada")

        return (
            f"El vendedor con más ventas en {sede} es "
            f"{row['vendedor']} con ${row['total_ventas']:,.0f} COP"
        )


    # 📊 Gráfico
    if action == "chart":
        title = intent.get("title", "Resultado")
        fig = bar_chart(df, title)
        return fig

    return "❌ Acción no soportada"
