# Plantilla de streamlit para proyectos
# Analisis de ventas
# Autor: Gerardo Figueroa
# Fecha: 26/05/26
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import seaborn as sns
from funciones import grafica_yoy, grafica_tendencia, calcular_analisis_abc, graficar_pareto, resultado_yoy, resultado_tendencia, resultado_pareto

archivo_seleccionado = "pronostico-ventas.csv"
df = pd.read_csv(archivo_seleccionado)

# ***************** manejo data frame ************************
# Ajustes finos: Elimino las columnas que no se van a utilizar
# cambia el nombre de la columa importe por ventas
df = df.rename(columns={'importe': 'ventas'})
columns_to_drop = ['id_pedido', 'id_cliente', 'hora', 'id_seccion']
df = df.drop(columns=columns_to_drop)

# Asegurarse de que la columna 'fecha' sea de tipo datetime
df['fecha'] = pd.to_datetime(df['fecha'], format='%d/%m/%Y', errors='coerce')

# Eliminar filas con fechas inválidas (si las hay)
df.dropna(subset=['fecha'], inplace=True)
# Extraer el año y el cuatrimestre
df['año'] = df['fecha'].dt.year
df['cuatrimestre'] = df['fecha'].dt.quarter

# Agrupar y sumar las ventas por año y cuatrimestre
#grafica yoy
ventas_cuatrimestrales = df.groupby(['año', 'cuatrimestre'])['ventas'].sum().reset_index()
# grafica tendencia
ventas_cuatrimestrales['periodo'] = ventas_cuatrimestrales['año'].astype(str) + '-Q' + ventas_cuatrimestrales['cuatrimestre'].astype(str)
# grafica abc pareto
df_resultado = calcular_analisis_abc(df, 'id_producto', 'producto', 'ventas')

# ventas cuatrimestrales horizontal
ventas_cuatrimestrales_pivot = ventas_cuatrimestrales.pivot(
    index='año',
    columns='cuatrimestre',
    values='ventas'
)
ventas_cuatrimestrales_pivot.columns = [f'Q{col}' for col in ventas_cuatrimestrales_pivot.columns]
ventas_cuatrimestrales_pivot['Total'] = ventas_cuatrimestrales_pivot.sum(axis=1)

# ventas cuatrimestrales porcentajes en forma horizontal
ventas_cuatrimestrales['porcentaje'] = (
    ventas_cuatrimestrales['ventas'].pct_change() * 100
)
resultado = ventas_cuatrimestrales[['año', 'cuatrimestre', 'porcentaje']]
resultado_pivot = resultado.pivot(
    index='año',
    columns='cuatrimestre',
    values='porcentaje'
)
resultado_pivot.columns = [f'Q{col}' for col in resultado_pivot.columns]
# Calculo abc pareto resumen
df_resultado = calcular_analisis_abc(df, 'id_producto', 'producto', 'ventas')

# Para ver el resumen ejecutivo por categoría:
resumen = df_resultado.groupby('categoria_abc').agg(
     total_productos=('id_producto', 'count'),
     total_ventas=('ventas', 'sum')
 ).assign(pct_ventas=lambda x: (x['total_ventas'] / x['total_ventas'].sum()) * 100)


# *************Deficion pagina principal******************
col1, col2 = st.columns([1, 2])  # proporción: más espacio para el título
with col1:
    st.image("images/img_empresarial.png", width=150)
with col2:
    st.title("Análisis de Ventas")
    st.write("Análisis historico de diagnóstico de 2023 a 2025")

# Explicacion del programa
with st.expander("Explicación del Programa"):
    st.write("""
            Explora datos estadísticos sobre las ventas de una manera simple e interactiva con una visión general del negocio.
            Se muestra la información del dataframe y las gráficas seleccionandolas es posible abrir/cerrar pestaña.
            Selecciona el informe/gráfica del panel izquierdo para su análisis 
             """)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write("**YoY:** Desglose mensual, trimestral y anual para identificar el crecimiento interanual.")
    with col2:
        st.write("**Tendencia:** Muestra las ventas a partir del inicio/fin de año del análisis.")
    with col3:
        st.write("**ABC Pareto:** Identificar el 20% de los productos que generan el 80% de los ingresos.")

with st.expander(f"Ver vista previa de {archivo_seleccionado} (10 filas)"):
    st.write(df.head(10))
#st.markdown("---")

#******************* fin programa ppal ***************************

# ******************Definicion panel lateral*************
st.sidebar.image("images/logo_verde.png") #, width=120)
opcion = st.sidebar.selectbox("Informes", ["YoY", "Tendencia", "ABC Pareto"])

#st.sidebar.header("Configuración")
with st.sidebar:
    #st.title("Panel Lateral")
    st.markdown("---")
    st.write("Generador de informes interactivo")
st.write(opcion)
if opcion == "YoY":
    with st.expander("Ver grafica YoY", expanded=True):
        fig = grafica_yoy(ventas_cuatrimestrales)
        st.pyplot(fig)
        st.write(ventas_cuatrimestrales_pivot)
    resultado_yoy()  
if opcion == "Tendencia":
    with st.expander("Ver grafica Tendencia", expanded=True):
        fig = grafica_tendencia(ventas_cuatrimestrales)
        st.pyplot(fig) 
        st.write(resultado_pivot)
    resultado_tendencia()    
if opcion == "ABC Pareto":
    with st.expander("Ver grafica ABC Pareto", expanded=True):
        fig = graficar_pareto(df_resultado, 'producto', 'ventas')
        st.pyplot(fig)   
        st.write(resumen)
    resultado_pareto()          
             
   
# *****************fin lateral ***********************

