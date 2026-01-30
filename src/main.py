import streamlit as st
import pandas as pd
import os
from agent.graph import agent_graph

# Configuración de la página
st.set_page_config(
    page_title="Agente Inteligente de Ventas",
    layout="wide"
)

st.title("🤖 Agente Inteligente de Ventas")
st.write("Consulta información de ventas usando lenguaje natural")

# Input del usuario
user_input = st.text_input(
    "🗣️ Escribe tu consulta:",
    placeholder="Ej: Quién fue el vendedor con más ventas en Medellín"
)

if user_input:
    with st.spinner("Analizando consulta..."):
        result = agent_graph(user_input)

    st.divider()

    # 📋 Resultado como DataFrame
    if isinstance(result, pd.DataFrame):
        st.subheader("📋 Resultado")
        st.dataframe(result)

    # 📊 Resultado como gráfico (matplotlib)
    elif hasattr(result, "axes"):  # suponiendo que sea un matplotlib Figure
        st.subheader("📊 Visualización")
        st.pyplot(result)

    # 💾 Resultado como archivo CSV
    elif isinstance(result, str) and result.endswith(".csv"):
        # Limpiar el nombre por si agent_graph devuelve un mensaje
        file_path = result
        if "Archivo guardado como" in result:
            file_path = result.split("Archivo guardado como")[-1].strip()

        if os.path.exists(file_path):
            st.success(f"Archivo generado correctamente: {file_path}")
            with open(file_path, "rb") as f:
                st.download_button(
                    label="⬇️ Descargar CSV",
                    data=f,
                    file_name=os.path.basename(file_path),
                    mime="text/csv"
                )
        else:
            st.error(f"No se encontró el archivo: {file_path}")

    # 📝 Resultado como texto
    else:
        st.success(result)
