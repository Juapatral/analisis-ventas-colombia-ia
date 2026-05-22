import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import pandas as pd

try:
    from data_loader import (
        load_order_master,
        load_customer_rfm,
        load_customer_segments,
    )
except ModuleNotFoundError:
    from app.data_loader import (
        load_order_master,
        load_customer_rfm,
        load_customer_segments,
    )


st.set_page_config(page_title="App de datos para e-commerce", layout="wide")

PLATZI_GREEN = "#98CA3F"
PLATZI_MINT = "#C9FF7A"
TECH_CYAN = "#35D8FF"
INK = "#0B1110"
CHART_SURFACE = "#F5F9EE"

PLOTLY_TEMPLATE = go.layout.Template(
    layout=go.Layout(
        colorway=[
            PLATZI_GREEN,
            TECH_CYAN,
            "#6B7CFF",
            "#16A394",
            "#C17CFF",
        ],
        font=dict(
            family="Inter, ui-sans-serif, system-ui, -apple-system, Segoe UI, sans-serif",
            color="#152016",
            size=13,
        ),
        title=dict(
            font=dict(color=INK, size=20),
            x=0.02,
            xanchor="left",
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor=CHART_SURFACE,
        hovermode="x unified",
        hoverlabel=dict(
            bgcolor=INK,
            bordercolor=PLATZI_GREEN,
            font=dict(color="#F7FAF2", size=13),
        ),
        margin=dict(l=34, r=24, t=74, b=34),
        xaxis=dict(
            gridcolor="rgba(11,17,16,0.08)",
            linecolor="rgba(11,17,16,0.14)",
            tickfont=dict(color="#556153"),
            title_font=dict(color="#33412F"),
            zeroline=False,
        ),
        yaxis=dict(
            gridcolor="rgba(11,17,16,0.08)",
            linecolor="rgba(11,17,16,0.14)",
            tickfont=dict(color="#556153"),
            title_font=dict(color="#33412F"),
            zeroline=False,
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#33412F"),
            title_font=dict(color=INK),
        ),
    )
)

pio.templates["platzi_course"] = PLOTLY_TEMPLATE
px.defaults.template = "platzi_course"

PLOTLY_CONFIG = {
    "displaylogo": False,
    "modeBarButtonsToRemove": [
        "lasso2d",
        "select2d",
        "autoScale2d",
        "toggleSpikelines",
    ],
    "responsive": True,
}

st.markdown(
    """
    <style>
        :root {
            --platzi-green: #98CA3F;
            --platzi-mint: #C9FF7A;
            --tech-cyan: #35D8FF;
            --ink: #0B1110;
            --glass-line: rgba(152, 202, 63, 0.22);
            --glass-surface: color-mix(in srgb, currentColor 7%, transparent);
            --glass-surface-strong: color-mix(in srgb, currentColor 11%, transparent);
            --glass-shadow: 0 18px 42px rgba(0, 0, 0, 0.16);
        }

        [data-testid="stAppViewContainer"] {
            color: inherit;
        }

        [data-testid="stHeader"] {
            backdrop-filter: blur(14px);
        }

        [data-testid="stMainBlockContainer"] {
            max-width: 1320px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        [data-testid="stSidebar"] {
            background:
                linear-gradient(180deg, #0B1110 0%, #111B16 100%);
            border-right: 1px solid rgba(201, 255, 122, 0.16);
        }

        [data-testid="stSidebar"] * {
            color: #F7FAF2;
        }

        [data-testid="stSidebar"] label p {
            color: rgba(247, 250, 242, 0.72);
            font-weight: 700;
            letter-spacing: 0;
        }

        [data-testid="stSidebar"] [data-baseweb="select"] > div {
            background: rgba(255, 255, 255, 0.1);
            border-color: rgba(201, 255, 122, 0.26);
            border-radius: 8px;
            box-shadow: none;
        }

        [data-testid="stSidebar"] [data-baseweb="select"] > div:hover {
            border-color: rgba(201, 255, 122, 0.7);
        }

        html, body, [class*="css"] {
            font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            letter-spacing: 0;
        }

        .course-hero {
            position: relative;
            overflow: hidden;
            margin-bottom: 1.2rem;
            padding: clamp(1.35rem, 2.8vw, 2.4rem);
            border: 1px solid rgba(152, 202, 63, 0.2);
            border-radius: 8px;
            background:
                linear-gradient(135deg, rgba(11, 17, 16, 0.98), rgba(22, 48, 26, 0.94));
            box-shadow: 0 24px 70px rgba(11, 17, 16, 0.16);
            animation: title-fade 420ms ease-out both;
        }

        .course-kicker {
            display: inline-flex;
            align-items: center;
            gap: 0.55rem;
            margin: 0 0 0.85rem;
            color: var(--platzi-mint);
            font-size: 0.8rem;
            font-weight: 800;
            letter-spacing: 0;
            text-transform: uppercase;
        }

        .course-kicker::before {
            width: 0.65rem;
            height: 0.65rem;
            border-radius: 999px;
            background: var(--platzi-green);
            box-shadow: 0 0 0 5px rgba(152, 202, 63, 0.16);
            content: "";
        }

        .course-hero h1 {
            max-width: 16ch;
            margin: 0;
            color: #FFFFFF;
            font-size: 3.55rem;
            line-height: 1.02;
            letter-spacing: 0;
        }

        .course-hero p {
            max-width: 44rem;
            margin: 0.95rem 0 0;
            color: rgba(247, 250, 242, 0.78);
            font-size: 1rem;
            line-height: 1.55;
        }

        h2, h3 {
            letter-spacing: 0;
        }

        [data-testid="stTabs"] [data-baseweb="tab-list"] {
            gap: 0.45rem;
            padding: 0.35rem;
            border: 1px solid var(--glass-line);
            border-radius: 8px;
            background:
                linear-gradient(135deg, rgba(152, 202, 63, 0.12), rgba(53, 216, 255, 0.03)),
                var(--glass-surface);
            box-shadow: var(--glass-shadow);
        }

        [data-testid="stTabs"] button[role="tab"] {
            min-height: 2.6rem;
            border-radius: 6px;
            color: inherit;
            opacity: 0.72;
            font-weight: 800;
            transition: background 180ms ease, opacity 180ms ease, transform 180ms ease;
        }

        [data-testid="stTabs"] button[role="tab"]:hover {
            background: rgba(152, 202, 63, 0.16);
            opacity: 1;
            transform: translateY(-1px);
        }

        [data-testid="stTabs"] button[aria-selected="true"] {
            color: inherit;
            background: linear-gradient(135deg, rgba(152, 202, 63, 0.34), rgba(201, 255, 122, 0.18));
            box-shadow: inset 0 0 0 1px rgba(201, 255, 122, 0.18);
            opacity: 1;
        }

        [data-testid="stTabs"] [data-baseweb="tab-highlight"] {
            display: none;
        }

        [data-testid="stMetric"] {
            min-height: 9.2rem;
            padding: 1.15rem 1.15rem 1rem;
            border: 1px solid var(--glass-line);
            border-radius: 8px;
            background:
                linear-gradient(145deg, rgba(152, 202, 63, 0.19), rgba(53, 216, 255, 0.035)),
                var(--glass-surface);
            box-shadow: var(--glass-shadow);
            transition: border-color 190ms ease, box-shadow 190ms ease, transform 190ms ease;
        }

        [data-testid="stMetric"]:hover {
            border-color: rgba(201, 255, 122, 0.52);
            background:
                linear-gradient(145deg, rgba(152, 202, 63, 0.23), rgba(53, 216, 255, 0.065)),
                var(--glass-surface-strong);
            box-shadow: 0 22px 48px rgba(0, 0, 0, 0.22);
            transform: translateY(-2px);
        }

        [data-testid="stMetricLabel"] p {
            color: inherit;
            font-weight: 800;
            opacity: 0.7;
        }

        [data-testid="stMetricValue"] {
            color: inherit;
            font-size: 1.95rem;
            font-weight: 850;
            line-height: 1.12;
            font-variant-numeric: tabular-nums;
            overflow-wrap: anywhere;
        }

        [data-testid="stMetricDelta"] {
            width: fit-content;
            margin-top: 0.55rem;
            padding: 0.22rem 0.5rem;
            border-radius: 999px;
            color: inherit;
            background:
                linear-gradient(135deg, rgba(53, 216, 255, 0.18), rgba(152, 202, 63, 0.12)),
                var(--glass-surface);
        }

        [data-testid="stMetricDelta"] p,
        [data-testid="stMetricDelta"] svg {
            color: inherit !important;
            fill: currentColor;
            opacity: 0.94;
        }

        [data-testid="stDataFrame"] {
            overflow: hidden;
            margin-top: 0.55rem;
            border: 1px solid var(--glass-line);
            border-radius: 8px;
            background:
                linear-gradient(145deg, rgba(152, 202, 63, 0.08), transparent),
                var(--glass-surface);
            box-shadow: var(--glass-shadow);
        }

        [data-testid="stPlotlyChart"] {
            overflow: hidden;
            margin-top: 0.55rem;
            border: 1px solid rgba(152, 202, 63, 0.14);
            border-radius: 8px;
            background: transparent;
            box-shadow: none;
        }

        [data-testid="stDataFrame"] {
            padding: 0.35rem;
        }

        [data-testid="stAlert"] {
            border: 1px solid rgba(152, 202, 63, 0.35);
            border-radius: 8px;
            background:
                linear-gradient(145deg, rgba(152, 202, 63, 0.16), rgba(53, 216, 255, 0.04)),
                var(--glass-surface);
        }

        @keyframes title-fade {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @media (max-width: 760px) {
            [data-testid="stMainBlockContainer"] {
                padding-top: 1.2rem;
            }

            .course-hero {
                padding: 1.25rem;
            }

            .course-hero h1 {
                font-size: 2.35rem;
            }

            [data-testid="stMetric"] {
                min-height: 8rem;
            }

            [data-testid="stMetricValue"] {
                font-size: 1.7rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="course-hero">
        <p class="course-kicker">Python para Ciencia de Datos con IA</p>
        <h1>Reporte gerencial de Ventas y Segmentos</h1>
        <p>Ventas, órdenes, clientes y segmentos RFM.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

@st.cache_data
def get_data():
    return load_order_master()

@st.cache_data
def get_segment_view() -> pd.DataFrame:
    segments = load_customer_segments()
    rfm = load_customer_rfm()
    merged = segments.merge(rfm, on="customer_unique_id", how="inner")
    return (
        merged
        .groupby("segment_name", as_index=False)
        .agg(
            customers=("customer_unique_id", "nunique"),
            recency_avg=("recency_days", "mean"),
            frequency_avg=("frequency", "mean"),
            monetary_avg=("monetary", "mean"),
            days_since_first_avg=("days_since_first_purchase", "mean"),
        )
        .round(2)
        .sort_values("monetary_avg", ascending=False)
        .reset_index(drop=True)
    )

tab_resumen, tab_segmentos = st.tabs(["Resumen", "Segmentos"])

with tab_resumen:

    order_master = get_data()

    departments = sorted(order_master["customer_department"].dropna().unique())

    selected_department = st.sidebar.selectbox(
        "Departamento",
        ["TODOS"] + departments,
    )

    filtered_orders = order_master.copy()

    # Si la persona elige un departamento, la app trabaja solo con esa vista.
    if selected_department != "TODOS":
        filtered_orders = filtered_orders.loc[
            filtered_orders["customer_department"].eq(selected_department)
        ].copy()

    orders = filtered_orders["order_id"].nunique()
    customers = filtered_orders["customer_unique_id"].nunique()
    sales = filtered_orders["payment_value_total"].sum()
    avg_ticket = sales / orders if orders else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Órdenes", f"{orders:,.0f}")
    col2.metric("Clientes", f"{customers:,.0f}")
    col3.metric("Ventas COP", f"${sales:,.0f}")
    col4.metric("Ticket promedio COP", f"${avg_ticket:,.0f}")

    orders_by_month = (
        filtered_orders
        .groupby("purchase_month", as_index=False)
        .agg(orders=("order_id", "nunique"))
    )

    if orders_by_month.empty:
        st.info("No hay órdenes para graficar con el filtro actual.")
    else:
        fig_orders = px.line(
            orders_by_month,
            x="purchase_month",
            y="orders",
            markers=True,
            title="Órdenes entregadas por mes",
            labels={
                "purchase_month": "Mes de compra",
                "orders": "Órdenes entregadas",
            },
        )

        fig_orders.update_traces(
            hovertemplate="Mes: %{x}<br>Órdenes: %{y:,.0f}<extra></extra>",
            line=dict(width=3),
            marker=dict(
                color=PLATZI_GREEN,
                line=dict(color=INK, width=1),
                size=8,
            ),
        )
        # {x} indica que use los valores de x.
        # {y} indica que uses los valores de y

        fig_orders.update_layout(
            xaxis_title="Mes y año de compra",
            yaxis_title="Cantidad de Órdenes entregadas",
        )

        st.plotly_chart(fig_orders, width="stretch", config=PLOTLY_CONFIG)

    st.subheader("Muestra de órdenes")
    if filtered_orders.empty:
        st.info("No hay órdenes para mostrar con el filtro actual.")
    else:
        st.dataframe(filtered_orders.head(50), width="stretch", hide_index=True)

with tab_segmentos:
    segment_view = get_segment_view()
    st.subheader("Clientes por segmento")

    if segment_view.empty:
        st.info("No hay segmentos para mostrar todavía.")
    else:
        cols = st.columns(5)
        for position in range(5):
            col = cols[position]
            row = segment_view.iloc[position]
            col.metric(
                label=row["segment_name"],
                value=f"{row['customers']:,.0f} clientes",
                delta=f"Ticket prom. ${row['monetary_avg']:,.0f}",
            )

        st.subheader("Mapa de segmentos RFM (Recencia, Frecuencia, Monetaria)")

        fig = px.treemap(
            segment_view.sort_values("monetary_avg", ascending=False),
            path=["segment_name"],
            values="customers",
            color="monetary_avg",
            color_continuous_scale=[
                [0, "#E6F4C4"],
                [0.58, PLATZI_GREEN],
                [1, "#173C24"],
            ],
            hover_data={
                "recency_avg": True,
                "frequency_avg": True,
                "monetary_avg": ":,.0f",
                "days_since_first_avg": True,
            },
            title="Segmentos. Tamaño = número de clientes; Color = monto promedio (COP)",
        )

        fig.update_traces(
            marker=dict(line=dict(color="rgba(255,255,255,0.74)", width=2)),
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Clientes: %{value:,.0f}<br>"
                "Monto promedio: $%{color:,.0f} COP<extra></extra>"
            ),
            textfont=dict(
                family="Inter, ui-sans-serif, system-ui, sans-serif",
                size=15,
            ),
            sort=False,
        )
        fig.update_layout(
            hovermode="closest",
            coloraxis_colorbar=dict(
                title="Monto<br>promedio",
                tickprefix="$",
                outlinewidth=0,
            ),
        )

        st.plotly_chart(fig, width="stretch", config=PLOTLY_CONFIG)
