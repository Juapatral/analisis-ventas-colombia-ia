# Análisis de Ventas y Segmentación de Clientes E-commerce

URL: https://juapatral-ventas-colombia.streamlit.app/

Este proyecto presenta una solución integral para el análisis de comportamiento transaccional y la segmentación de clientes en un entorno de e-commerce mediante el uso de aprendizaje automático (Machine Learning). La aplicación permite transformar datos transaccionales crudos en grupos estratégicos de clientes utilizando el modelo RFM (Recency, Frequency, Monetary) y el algoritmo de clustering KMeans.

## Resumen de Resultados
- **Dataset**: Datos sintéticos de un e-commerce en Colombia.
- **Volumen**: 18.500 órdenes procesadas.
- **Base de Clientes**: 9.739 clientes únicos analizados.
- **Modelado**: Implementación de segmentación conductual basada en la frescura de compra, frecuencia de transacciones y valor monetario total.

## El Problema
En el sector e-commerce, tratar a todos los clientes por igual resulta en estrategias de marketing ineficientes. Las empresas enfrentan el reto de identificar quiénes son sus clientes más valiosos, quiénes están en riesgo de abandono y cuáles tienen potencial de crecimiento. Sin una segmentación basada en datos, la toma de decisiones se vuelve subjetiva y los recursos se desperdician en campañas masivas sin personalización.

## El Producto
Se desarrolló una aplicación interactiva con **Streamlit** que permite a los usuarios:
1. **Explorar Métricas de Ventas**: Visualizar la evolución temporal de las órdenes y el desempeño comercial.
2. **Segmentación Predictiva**: Aplicar el algoritmo KMeans para agrupar clientes según sus similitudes en el espacio RFM.
3. **Perfilamiento de Clientes**: Analizar las características distintivas de cada segmento (ej. Clientes VIP, Clientes en Riesgo, Clientes Esporádicos).
4. **Visualización Avanzada**: Gráficos interactivos desarrollados con Plotly para una exploración profunda de los datos.

## Límites del Proyecto
- **Naturaleza de los Datos**: El conjunto de datos es sintético y ha sido diseñado con propósitos educativos y de demostración de portafolio.
- **Alcance Temporal**: El análisis se limita al periodo de tiempo contenido en el dataset, sin integración de datos en tiempo real.
- **Variables**: La segmentación se basa exclusivamente en variables transaccionales (RFM), sin incluir datos demográficos o psicográficos.

## Estructura del Proyecto
```text
├── app/                # Código fuente de la aplicación Streamlit
├── data/               # Conjuntos de datos (crudos y procesados)
├── notebooks/          # Jupyter Notebooks con el análisis exploratorio y modelado
├── pyproject.toml      # Configuración de dependencias del proyecto
├── uv.lock             # Archivo de bloqueo de dependencias (uv)
└── README.md           # Documentación del proyecto
```

## Tecnologías Utilizadas
Python: Lenguaje principal.
Pandas: Manipulación y limpieza de datos.
Scikit-learn: Implementación del modelo de clustering KMeans.
Plotly: Generación de visualizaciones interactivas.
Streamlit: Creación del dashboard de usuario.
Cómo ejecutar localmente
Este proyecto utiliza uv para la gestión de dependencias, garantizando una instalación rápida y reproducible.

### Clonar el repositorio:

```bash
git clone <url-del-repositorio>
cd data-science-para-ecommerce
```
### Instalar dependencias: Si tienes uv instalado:
```bash
uv add pandas
```

### Alternativamente, puedes usar pip con el archivo generado o el pyproject.toml.

## Ejecutar la aplicación:

```bash
uv run streamlit run app/main.py
```

Autor: Juapatral. 
Objetivo: Proyecto de portafolio para demostrar capacidades en Ciencia de Datos y Desarrollo de Aplicaciones Analíticas.