import streamlit as st
import pandas as pd
import plotly.express as px
import io

st.set_page_config(page_title="Tablero de Reportes", layout="wide")

st.title("📊 Control de Parámetros Diarios y Mensuales")

# 1. Carga del archivo diario
uploaded_file = st.file_uploader("Sube el archivo del día (CSV o Excel)", type=["csv", "xlsx"])

if uploaded_file is not None:
    # Leer datos según el formato
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
    
    st.success("Archivo cargado correctamente")
    
    # 2. Resumen Estadístico
    st.header("1. Resumen Estadístico")
    st.dataframe(df.describe())
    
    # 3. Visualizaciones
    st.header("2. Gráficos interactivos")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Gráfico de Pastel (Distribución)")
        col_pie = st.selectbox("Selecciona la variable categórica:", df.columns, key="pie")
        fig_pie = px.pie(df, names=col_pie, title=f"Distribución por {col_pie}")
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with col2:
        st.subheader("Histograma (Frecuencias)")
        cols_numericas = df.select_dtypes(include=['float64', 'int64']).columns
        if len(cols_numericas) > 0:
            col_hist = st.selectbox("Selecciona la variable numérica:", cols_numericas, key="hist")
            fig_hist = px.histogram(df, x=col_hist, title=f"Histograma de {col_hist}")
            st.plotly_chart(fig_hist, use_container_width=True)
        else:
            st.warning("No hay columnas numéricas para el histograma.")
            
    # 4. Generación y descarga del informe mensual en Excel
    st.header("3. Descargar Informe Consolidador")
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Reporte_Procesado', index=False)
        
    st.download_button(
        label="📥 Descargar Reporte en Excel",
        data=buffer.getvalue(),
        file_name="informe_mensual_parametros.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
