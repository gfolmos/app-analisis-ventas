# 📊 Commercial Sales Analytics & Diagnosis Platform 
Una suite interactiva de inteligencia de negocio (BI) para el diagnóstico y análisis estratégico de ventas históricas. Construida sobre Streamlit, la plataforma procesa de forma dinámica sets de datos transaccionales para estructurar auditorías comerciales mediante análisis de crecimiento interanual (YoY), mapas de tendencias de continuidad por cuatrimestre y segmentaciones ABC de Pareto, aislando el 20% de los productos críticos que catalizan el 80% del flujo de ingresos del negocio.

## 🎯 Características Principales
* 📈 Análisis de Crecimiento YoY (Year-over-Year): Cuadros de mando dinámicos y matrices dinámicas (pivot tables) con desglose interanual y cuatrimestral de ingresos consolidados.
* 📉 Monitoreo de Tendencia Secuencial: Proyecciones y trazados temporales cuatrimestrales estructurados con cálculo integrado de variaciones porcentuales marginales ($pct\_change$).
* 🏅 Motor de Segmentación ABC (Clasificación de Pareto): Algoritmo automatizado que procesa SKU/Productos y los categoriza en zonas de importancia financiera (A, B, C) según su aporte acumulado a la facturación.
* 🧹 Pipeline Automático de ETL: Limpieza e ingeniería de características en tiempo real. Formatea marcas de tiempo, reestructura nomenclatura financiera e inyecta segmentaciones cronológicas sin alterar la persistencia del archivo de origen.
* 🏗️ Estructura del Proyecto
  El repositorio sigue un patrón de diseño desacoplado, separando la interfaz web y la limpieza inicial de la lógica de procesamiento matemático y renderizado de gráficos

```text
.
├── images/
│   ├── img_empresarial.png              # Identidad visual de la suite en el encabezado
│   └── logo_verde.png                   # Logotipo corporativo de la sección de navegación
├── app.py                               # Orquestador del pipeline de datos y UI de Streamlit
├── funciones.py                         # Núcleo de cálculo numérico, reglas ABC y gráficos de Matplotlib/Seaborn
├── pronostico-ventas.csv                # Repositorio transaccional de ventas del negocio (2023 - 2025)
└── requirements.txt                     # Listado de dependencias para entornos de producción

🛠️ Requisitos Previos e InstalaciónSigue estos pasos secuenciales para aislar el entorno operativo y levantar el sistema localmente:
1. Clonar el Repositorio
Bash
git clone https://github.com/tu-usuario/tu-repositorio.git
cd tu-repositorio
2. Crear y Activar el Entorno VirtualSe recomienda el aislamiento de paquetes para asegurar la consistencia del runtime de Python
3. Instalar Dependencias del SistemaCon el entorno virtual inicializado, instala las dependencias de ciencia de datos requeridas:
Bash
pip install --upgrade pip
pip install -r requirements.txt
Nota sobre dependencias: El archivo requirements.txt del proyecto integra marcos de trabajo estables: streamlit, pandas, matplotlib y seaborn.
🚀 Cómo Ejecutar la Aplicación
Para desplegar la infraestructura web local de análisis, ejecuta el siguiente comando en la raíz del proyecto:
Bash
streamlit run app.py
Una vez levantado el servidor de desarrollo, la aplicación se abrirá automáticamente en tu navegador web:Local URL: http://localhost:8501

💡Guía Operativa de Informes
La plataforma distribuye el análisis del negocio en tres perspectivas estratégicas accesibles desde el panel lateral:
A. Informe YoY (Year-over-Year)Calcula el volumen global de facturación y mapea la evolución por cuatrimestre (Q1 a Q4) organizando los datos de forma horizontal para auditorías contables fluidas.
B. Análisis de TendenciaRenderiza gráficos de líneas continuas enlazando la cronología temporal desde el inicio del periodo de análisis, permitiendo localizar valles y picos de estacionalidad comercial.
C. Clasificación ABC de ParetoPresenta un resumen ejecutivo de inventario agrupado por categoría. Muestra un gráfico de Pareto que segmenta el catálogo bajo la siguiente estructura teórica:
Clase A: Productos estrella (máxima rentabilidad, control estricto).
Clase B: Productos de rotación y aporte financiero intermedio.
Clase C: Artículos de alto volumen físico pero bajo impacto en el flujo neto de caja.Analisis de ventas
