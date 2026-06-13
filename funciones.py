# Funciones
# Autor: Gerardo Figueroa
# Fecha: 26/05/26
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import streamlit as st

# grafica yoy
def grafica_yoy(df):
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.barplot(
    x='cuatrimestre',
    y='ventas',
    hue='año',
    data=df,
    palette='viridis',
    ax=ax   
    )
    ax.set_xlabel('Cuatrimestre')
    ax.set_ylabel('Ventas Totales')
    ax.set_title('Ventas Totales por Cuatrimestre y Año')
    ax.tick_params(axis='x', rotation=0)
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    ax.legend(title='Año')
    plt.tight_layout()
    return fig
    
# grafica tendencia
def grafica_tendencia(df):
    fig, ax = plt.subplots(figsize=(14, 7))
    sns.lineplot(
        x='periodo',
        y='ventas',
        data=df,
        marker='o',
        color='darkblue',
        ax=ax
    )
    ax.set_xlabel('Periodo (Año-Cuatrimestre)')
    ax.set_ylabel('Ventas Totales')
    ax.set_title('Tendencia Continua de Ventas Totales por Cuatrimestre (2023-2025)')
    plt.xticks(rotation=45, ha='right')
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    fig.tight_layout()
    return fig

# analisis de pareto
def calcular_analisis_abc(df, col_producto_id, col_producto_nombre, col_ventas):
    """Realiza el análisis ABC (Pareto) sobre un DataFrame.

    Clasifica los productos en categorías A, B y C según sus ventas.
    """
    # 1. Agrupar por producto y sumar ventas
    df_abc = (
        df.groupby([col_producto_id, col_producto_nombre])[col_ventas]
        .sum()
        .reset_index()
    )

    # 2. Ordenar de mayor a menor venta
    df_abc = df_abc.sort_values(by=col_ventas, ascending=False).reset_index(
        drop=True
    )

    # 3. Calcular ingresos acumulados y porcentaje acumulado
    df_abc["ventas_acumuladas"] = df_abc[col_ventas].cumsum()
    total_ventas = df_abc[col_ventas].sum()
    df_abc["porcentaje_acumulado"] = (
        df_abc["ventas_acumuladas"] / total_ventas
    ) * 100

    # 4. Asignar categorías ABC (Umbrales: A <= 80%, B <= 95%, C > 95%)
    condiciones = [
        df_abc["porcentaje_acumulado"] <= 80.0,
        (df_abc["porcentaje_acumulado"] > 80.0)
        & (df_abc["porcentaje_acumulado"] <= 95.0),
        df_abc["porcentaje_acumulado"] > 95.0,
    ]
    categorias = ["A", "B", "C"]

    df_abc["categoria_abc"] = np.select(condiciones, categorias, default="C")

    return df_abc

# grafica analisis de pareto
def graficar_pareto(df_abc, col_producto, col_ventas):
    """Genera e integra un diagrama de Pareto interactivo en Streamlit."""
    st.subheader("📊 Diagrama de Pareto & Clasificación ABC")

    # 1. Control interactivo para el Analista / Usuario
    max_productos = min(len(df_abc), 100)
    top_n = st.slider(
        "Selecciona el número de productos a visualizar:",
        min_value=5,
        max_value=max_productos,
        value=min(30, max_productos),
    )

    df_plot = df_abc.head(top_n)

    # 2. Renderizar Métricas de Negocio (KPIs)
    ventas_totales = df_abc[col_ventas].sum()
    productos_a = df_abc[df_abc["categoria_abc"] == "A"]
    ventas_a = productos_a[col_ventas].sum()

    col1, col2, col3 = st.columns(3)
    col1.metric("Ventas Totales", f"${ventas_totales:,.2f}")
    col2.metric("Productos en Cat. A", f"{len(productos_a)}")
    col3.metric(
        "% Ventas Cat. A", f"{(ventas_a / ventas_totales) * 100:.1f}%", "Pareto"
    )

    # 3. Construcción del gráfico (Matplotlib)
    fig, ax1 = plt.subplots(figsize=(12, 5))

    # Paleta de colores para las barras
    colores = df_plot["categoria_abc"].map(
        {"A": "#2ecc71", "B": "#f1c40f", "C": "#e74c3c"}
    )

    # Eje principal (Barras)
    ax1.bar(df_plot[col_producto], df_plot[col_ventas], color=colores, alpha=0.7)
    ax1.set_xlabel("Producto")
    ax1.set_ylabel("Ventas", color="#2c3e50")
    ax1.tick_params(axis="y", labelcolor="#2c3e50")
    plt.xticks(rotation=45, ha="right")

    # Eje secundario (Línea acumulada)
    ax2 = ax1.twinx()
    ax2.plot(
        df_plot[col_producto],
        df_plot["porcentaje_acumulado"],
        color="#34495e",
        marker="o",
        linewidth=2,
    )
    ax2.axhline(80, color="green", linestyle="--", alpha=0.5, label="Límite A (80%)")
    ax2.axhline(95, color="orange", linestyle="--", alpha=0.5, label="Límite B (95%)")
    ax2.set_ylabel("% Acumulado", color="#34495e")
    ax2.tick_params(axis="y", labelcolor="#34495e")
    ax2.set_ylim(0, 105)

    fig.tight_layout()

    # 4. Desplegar en Streamlit
    # st.pyplot(fig)
    return fig

# Explicacion del analisis ejecutivo
def resultado_yoy():
    st.write("""
            ***Análisis Ejecutivo Breve (Takeaways)*** \n
            El histórico muestra un crecimiento consolidado en la facturación anual, pasando de 262K (2023) a 278K (2024)
            y alcanzando un pico de $379K en 2025 (+36.3% vs 2024). Sin embargo, el comportamiento interno revela una fuerte estacionalidad y una señal de alerta en el cierre del último año. \n
            ***Recomendaciones Estratégicas*** \n
            1.- Auditoría Urgente de Q4-2025: Se requiere investigar la causa raíz de la caída del 45% en el último cuatrimestre. Analizas las posibles causas como falta de stock, perdida de clientes o comportamiento del mercado. \n    
            2.- Suavizar la curva de estacionalidad: Depender casi a la mitad de un solo cuatrimestre (Q1) genera un riesgo operativo y de flujo de caja elevado. Se sugiere diseñar estrategias de retención o promociones cruzadas para apuntalar los cierres de año (Q4). 
            """)

def resultado_tendencia():
    st.write("""
            ***Análisis Ejecutivo Breve (Takeaways)*** \n
            El Fenómeno "Bolas de Nieve" en Q1: La tendencia secuencial más fuerte es el salto de Q4 a Q1. En 2024 el salto fue de +198.3% y en 2025 se aceleró a un impresionante +263.1%. Todo el esfuerzo comercial e ingresos se están concentrando en los primeros 4 meses del año.
            La Gravedad del Cierre 2025 (Q3 ➡️ Q4): Aunque la tendencia a la baja en Q4 es normal en tu histórico, la caída de fines de 2025 (-66.8%) rompió los parámetros normales (donde caía alrededor del -28%). Es la contracción secuencial más severa registrada en la base de datos. \n
            ***Recomendaciones Estratégicas*** \n
            La tendencia actual muestra un negocio con dependencia extrema del arranque de año. Operativamente, esto es un reto gigante para la gestión de caja (cash flow), ya que el dinero recaudado en Q1 debe financiar la tendencia bajista de los siguientes 8 meses. \n
            Se sugiere analizar los picos de ventas y verificar la dependencias de ventas al inicio del año  
            """)    
    
def resultado_pareto():
    st.write("""
            ***Análisis Ejecutivo Breve (Takeaways)*** \n
            La concentración de los ingresos del negocio es altamente eficiente: solo 21 productos generan prácticamente el 80% de la facturación total. El catálogo completo es compacto (40 productos en total), lo que facilita una gestión de control y optimización de inventario muy agresiva. 
            Eficiencia de Pareto Comercial: Tus 21 productos de la Categoría A sostienen la estructura financiera de la empresa ($732K). Cualquier quiebre de stock (out-of-stock) en este grupo impactaría de forma catastrófica el flujo de caja del negocio.
            Catálogo Sano: A diferencia de otras operaciones donde la Categoría C (cola larga) representa el 70% u 80% de los productos con apenas el 5% de las ventas (generando altos costos de almacenamiento), tu Categoría C es de solo 7 productos. Esto significa que tienes muy pocas "referencias muertas" o inventario atrapado. \n
            ***Recomendaciones Estratégicas*** \n
            1.- Estrategia para Categoría A (Blindaje): Implementar políticas de inventario de seguridad estrictas, contratos de suministro prioritarios con proveedores y revisiones de margen semanales para estos 21 SKUs. \n
            2.- Optimización de la Categoría C (Racionalización): Evaluar si estos 7 productos son complementarios necesarios (ganchos de venta) o si pueden ser descontinuados para liberar capital de trabajo y espacio logístico, redirigiendo ese esfuerzo a potenciar la Categoría B.
            """)        