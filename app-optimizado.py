# análisis de ventas optimizado
import pandas as pd
import streamlit as st
from pathlib import Path
from funciones import (
    grafica_yoy, grafica_tendencia, calcular_analisis_abc, 
    graficar_pareto, resultado_yoy, resultado_tendencia, resultado_pareto
)

# ==========================================
# 1. CONFIGURACIÓN DE LA PÁGINA
# ==========================================
st.set_page_config(layout="wide", page_title="Análisis de Ventas", page_icon="📊")


# ==========================================
# 2. CAPA DE DATOS (ETL Eficiente con Caché)
# ==========================================
@st.cache_data
def pipeline_limpieza_datos(ruta_csv):
    """Carga y limpia el dataset base una sola vez."""
    df = pd.read_csv(ruta_csv)
    
    # Ajustes finos y renombrado
    df = df.rename(columns={'importe': 'ventas'})
    columns_to_drop = ['id_pedido', 'id_cliente', 'hora', 'id_seccion']
    df = df.drop(columns=columns_to_drop, errors='ignore')
    
    # Manejo estricto de fechas
    df['fecha'] = pd.to_datetime(df['fecha'], format='%d/%m/%Y', errors='coerce')
    df.dropna(subset=['fecha'], inplace=True)
    
    # Ingeniería de características
    df['año'] = df['fecha'].dt.year
    df['cuatrimestre'] = df['fecha'].dt.quarter
    return df

@st.cache_data
def generar_metricas_cuatrimestrales(df):
    """Procesa agrupaciones cronológicas y cálculos YoY."""
    ventas_cuat = df.groupby(['año', 'cuatrimestre'])['ventas'].sum().reset_index()
    ventas_cuat['periodo'] = ventas_cuat['año'].astype(str) + '-Q' + ventas_cuat['cuatrimestre'].astype(str)
    
    # Tabla Pivot de Ventas
    pivot_ventas = ventas_cuat.pivot(index='año', columns='cuatrimestre', values='ventas')
    pivot_ventas.columns = [f'Q{col}' for col in pivot_ventas.columns]
    pivot_ventas['Total'] = pivot_ventas.sum(axis=1)
    
    # Tabla Pivot de Porcentajes YoY
    ventas_cuat['porcentaje'] = ventas_cuat['ventas'].pct_change() * 100
    pivot_porcentajes = ventas_cuat.pivot(index='año', columns='cuatrimestre', values='porcentaje')
    pivot_porcentajes.columns = [f'Q{col}' for col in pivot_porcentajes.columns]
    
    return ventas_cuat, pivot_ventas, pivot_porcentajes


# Ejecución controlada del pipeline
ARCHIVO_VENTAS = "pronostico-ventas.csv"
df_base = pipeline_limpieza_datos(ARCHIVO_VENTAS)
ventas_cuatrimestrales, ventas_cuatrimestrales_pivot, resultado_pivot = generar_metricas_cuatrimestrales(df_base)


# ==========================================
# 3. INTERFAZ GRÁFICA PRINCIPAL (UI)
# ==========================================
col1, col2 = st.columns([1, 2])
with col1:
    img_banner = Path("images/img_empresarial.png")
    if img_banner.exists():
        st.image(str(img_banner), width=150)
with col2:
    st.title("Análisis de Ventas")
    st.write("📈 Análisis histórico de diagnóstico empresarial (2023 a 2025)")

with st.expander("Explicación del Programa"):
    st.write("""
        Explora datos estadísticos sobre las ventas de una manera simple e interactiva con una visión general del negocio.
        Seleccione el informe del panel izquierdo para actualizar los cuadros de mando.
    """)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.write("**📈 YoY:** Crecimiento interanual para identificar estacionalidad.")
    with c2:
        st.write("**📉 Tendencia:** Línea continua cronológica de rendimiento de ingresos.")
    with c3:
        st.write("**🏅 ABC Pareto:** Identificación del 20% de productos críticos (Regla 80/20).")

with st.expander(f"Ver vista previa de {ARCHIVO_VENTAS} (10 filas)"):
    st.write(df_base.head(10))


# ==========================================
# 4. PANEL LATERAL Y RENDERIZADO BAJO DEMANDA
# ==========================================
logo_lateral = Path("images/logo_verde.png")
if logo_lateral.exists():
    st.sidebar.image(str(logo_lateral))

st.sidebar.markdown("---")
opcion = st.sidebar.selectbox("Informes Disponibles", ["YoY", "Tendencia", "ABC Pareto"])

with st.sidebar:
    st.markdown("---")
    st.caption("Generador de informes interactivo v1.2")

st.write(f"### Reporte Seleccionado: {opcion}")

# Renderizado condicional inteligente (Solo calcula lo que el usuario va a ver)
if opcion == "YoY":
    with st.expander("Ver gráfica YoY", expanded=True):
        fig = grafica_yoy(ventas_cuatrimestrales)
        st.pyplot(fig)
        st.dataframe(ventas_cuatrimestrales_pivot)
    resultado_yoy()  

elif opcion == "Tendencia":
    with st.expander("Ver gráfica Tendencia", expanded=True):
        fig = grafica_tendencia(ventas_cuatrimestrales)
        st.pyplot(fig) 
        st.dataframe(resultado_pivot)
    resultado_tendencia()    

elif opcion == "ABC Pareto":
    # El cálculo pesado de Pareto SOLO ocurre si el usuario entra a esta pestaña
    df_resultado = calcular_analisis_abc(df_base, 'id_producto', 'producto', 'ventas')
    
    resumen = df_resultado.groupby('categoria_abc').agg(
        total_productos=('id_producto', 'count'),
        total_ventas=('ventas', 'sum')
    ).assign(pct_ventas=lambda x: (x['total_ventas'] / x['total_ventas'].sum()) * 100)
    
    with st.expander("Ver gráfica ABC Pareto", expanded=True):
        fig = graficar_pareto(df_resultado, 'producto', 'ventas')
        st.pyplot(fig)   
        st.dataframe(resumen)
    resultado_pareto()