"""Sub-graficos de componentes Prophet: tendencia, estacionalidad anual (desplegada
en el tiempo completo) y residuales."""
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from config import COL_REAL, COL_PROY, COL_MUTED, COL_GRID, COL_TEXT, MESES_ES


def _layout_base(height=280):
    return dict(
        height=height,
        margin=dict(l=10, r=10, t=46, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COL_TEXT, family="Archivo"),
        showlegend=False,
        xaxis=dict(showgrid=False, linecolor=COL_GRID, tickfont=dict(color=COL_MUTED, size=11)),
        yaxis=dict(showgrid=True, gridcolor=COL_GRID, zeroline=False,
                   tickfont=dict(color=COL_MUTED, size=11), tickprefix="$", separatethousands=True),
    )


def _grafico_tendencia(sub):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=sub["Fecha"], y=sub["trend"],
        mode="lines",
        line=dict(color=COL_REAL, width=2.4, shape="spline", smoothing=0.6),
        hovertemplate="<b>%{customdata}</b><br>Tendencia: $%{y:,.0f}<extra></extra>",
        customdata=sub["EtiquetaMes"],
    ))
    fig.update_layout(_layout_base())
    fig.update_layout(title=dict(text="Tendencia (componente trend)", font=dict(color=COL_TEXT, size=14), x=0.0))
    return fig


def _grafico_estacionalidad(sub):
    """Componente yearly desplegado a lo largo de TODO el periodo (historico + futuro).

    Muestra como el efecto estacional se repite cada año. Cada onda completa
    representa un ciclo anual del modelo Prophet.
    """
    df = sub.copy().sort_values("Fecha")

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df["Fecha"], y=df["yearly"],
        mode="lines",
        line=dict(color=COL_PROY, width=2.2, shape="spline", smoothing=0.5),
        hovertemplate="<b>%{customdata}</b><br>Efecto estacional: $%{y:,.0f}<extra></extra>",
        customdata=df["EtiquetaMes"],
    ))
    fig.add_hline(y=0, line_width=1, line_dash="dot", line_color=COL_MUTED, opacity=0.4)

    fig.update_layout(_layout_base())
    fig.update_layout(
        title=dict(text="Estacionalidad anual (componente yearly)",
                   font=dict(color=COL_TEXT, size=14), x=0.0),
    )
    return fig


def _grafico_residuales(df_real):
    df = df_real.copy()
    df["residual"] = df["VentaActual"] - df["yhat"]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df["Fecha"], y=df["residual"],
        mode="markers",
        marker=dict(size=6, color=COL_REAL, opacity=0.7, line=dict(width=0.5, color=COL_GRID)),
        hovertemplate="<b>%{customdata}</b><br>Residual: $%{y:,.0f}<extra></extra>",
        customdata=df["EtiquetaMes"],
    ))
    fig.add_hline(y=0, line_width=1, line_dash="dot", line_color=COL_MUTED, opacity=0.5)

    fig.update_layout(_layout_base())
    fig.update_layout(title=dict(
        text="Residuales en historico (ruido = real - ajuste)",
        font=dict(color=COL_TEXT, size=14), x=0.0,
    ))
    return fig


def tiene_componentes_prophet(sub):
    requeridas = {"trend", "yearly", "yhat"}
    if not requeridas.issubset(sub.columns): return False
    return sub[list(requeridas)].notna().any().all()


def render_componentes_prophet(sub, df_real):
    if not tiene_componentes_prophet(sub):
        return

    st.markdown("### Componentes del modelo Prophet")
    st.markdown(
        '<p class="footnote">Descomposicion del modelo: tendencia subyacente, '
        'patron estacional que se repite cada año, y residual no explicado por el modelo.</p>',
        unsafe_allow_html=True,
    )

    st.plotly_chart(_grafico_tendencia(sub), use_container_width=True,
                    config={"displayModeBar": False})

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(_grafico_estacionalidad(sub), use_container_width=True,
                        config={"displayModeBar": False})
    with c2:
        if not df_real.empty and "yhat" in df_real.columns:
            st.plotly_chart(_grafico_residuales(df_real), use_container_width=True,
                            config={"displayModeBar": False})
        else:
            st.info("No hay historico para calcular residuales.")
