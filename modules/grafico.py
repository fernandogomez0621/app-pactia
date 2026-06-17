"""Grafico de lineas: historico + pronostico + banda IC 95% visible.

Mejoras respecto a la version original:
- Opacidad de la banda subida (0.18 -> 0.35) para que se vea sobre fondo oscuro
- Bordes superior e inferior dibujados con lineas finas (no width=0)
- Puente desde el ultimo punto historico hacia el primer punto proyectado para
  que la banda conecte visualmente con el inicio del pronostico
- Hover del pronostico incluye yhat_lower y yhat_upper como rango
"""
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from config import COL_REAL, COL_PROY, COL_MUTED, COL_GRID, COL_TEXT


def _trazo_historico(df_real):
    return go.Scatter(
        x=df_real["Fecha"], y=df_real["VentaActual"],
        mode="lines+markers", name="Historico",
        line=dict(color=COL_REAL, width=2.6, shape="spline", smoothing=0.6),
        marker=dict(size=5, color=COL_REAL),
        hovertemplate="<b>%{customdata}</b><br>Venta: $%{y:,.0f}<extra>Historico</extra>",
        customdata=df_real["EtiquetaMes"],
    )


def _trazo_pronostico(df_proy_plot, df_proy):
    """Linea del pronostico, con hover que tambien muestra rango IC si existe."""
    # Si hay yhat_lower/upper, incluirlos en customdata para el hover
    has_ic = ("yhat_lower" in df_proy_plot.columns and
              "yhat_upper" in df_proy_plot.columns and
              df_proy_plot["yhat_lower"].notna().any())

    if has_ic:
        custom = df_proy_plot[["EtiquetaMes", "yhat_lower", "yhat_upper"]].values
        hover = (
            "<b>%{customdata[0]}</b><br>"
            "Proyeccion: $%{y:,.0f}<br>"
            "IC 95%: $%{customdata[1]:,.0f} \u2013 $%{customdata[2]:,.0f}"
            "<extra>Pronostico</extra>"
        )
    else:
        custom = df_proy_plot["EtiquetaMes"]
        hover = "<b>%{customdata}</b><br>Proyeccion: $%{y:,.0f}<extra>Pronostico</extra>"

    return go.Scatter(
        x=df_proy_plot["Fecha"], y=df_proy_plot["VentaActual"],
        mode="lines+markers", name="Pronostico",
        line=dict(color=COL_PROY, width=2.6, dash="dash", shape="spline", smoothing=0.6),
        marker=dict(size=5, color=COL_PROY),
        hovertemplate=hover,
        customdata=custom,
    )


def _construir_df_banda(df_real, df_proy):
    """Construye un DataFrame para la banda IC con puente desde el ultimo real.

    El puente hace que la banda nazca exactamente del ultimo punto real
    (yhat_lower = yhat_upper = VentaActual en ese punto), conectando
    visualmente con el inicio del pronostico.
    """
    if df_proy.empty:
        return pd.DataFrame()
    if "yhat_lower" not in df_proy.columns or "yhat_upper" not in df_proy.columns:
        return pd.DataFrame()
    if df_proy["yhat_lower"].isna().all() or df_proy["yhat_upper"].isna().all():
        return pd.DataFrame()

    banda = df_proy[["Fecha", "EtiquetaMes", "yhat_lower", "yhat_upper"]].copy()

    if not df_real.empty:
        # Puente: el ultimo punto real con yhat_lower=yhat_upper=VentaActual
        ultimo = df_real.iloc[-1]
        puente = pd.DataFrame({
            "Fecha":       [ultimo["Fecha"]],
            "EtiquetaMes": [ultimo["EtiquetaMes"]],
            "yhat_lower":  [ultimo["VentaActual"]],
            "yhat_upper":  [ultimo["VentaActual"]],
        })
        banda = pd.concat([puente, banda], ignore_index=True)

    return banda


def _trazos_banda_ic(banda):
    """Dos trazos: borde superior (linea fina) y borde inferior (linea fina + fill).

    El fill="tonexty" rellena entre el trazo lower y el inmediatamente anterior
    (el upper). Por eso es CRITICO el orden: primero upper, despues lower.
    """
    if banda.empty:
        return []

    BORDER_COLOR = "rgba(217, 96, 59, 0.55)"      # COL_PROY al 55%
    FILL_COLOR   = "rgba(217, 96, 59, 0.30)"      # COL_PROY al 30%

    upper = go.Scatter(
        x=banda["Fecha"], y=banda["yhat_upper"],
        mode="lines",
        line=dict(color=BORDER_COLOR, width=1),
        showlegend=False,
        hovertemplate="<b>%{customdata}</b><br>Limite superior: $%{y:,.0f}<extra>IC 95%</extra>",
        customdata=banda["EtiquetaMes"],
        name="IC superior",
    )
    lower = go.Scatter(
        x=banda["Fecha"], y=banda["yhat_lower"],
        mode="lines",
        line=dict(color=BORDER_COLOR, width=1),
        fill="tonexty",
        fillcolor=FILL_COLOR,
        name="IC 95%",
        hovertemplate="<b>%{customdata}</b><br>Limite inferior: $%{y:,.0f}<extra>IC 95%</extra>",
        customdata=banda["EtiquetaMes"],
    )
    return [upper, lower]


def construir_grafico(df_real, df_proy, df_proy_plot):
    fig = go.Figure()

    # 1. Banda IC (con puente). Debe ir primero para quedar al fondo.
    banda = _construir_df_banda(df_real, df_proy)
    for trazo in _trazos_banda_ic(banda):
        fig.add_trace(trazo)

    # 2. Historico
    if not df_real.empty:
        fig.add_trace(_trazo_historico(df_real))

    # 3. Pronostico
    if not df_proy_plot.empty:
        fig.add_trace(_trazo_pronostico(df_proy_plot, df_proy))

    # 4. Linea vertical en el punto de corte real -> pronostico
    if not df_real.empty and not df_proy.empty:
        x_corte = df_real["Fecha"].iloc[-1]
        fig.add_vline(x=x_corte, line_width=1, line_dash="dot",
                      line_color=COL_MUTED, opacity=0.5)
        fig.add_annotation(x=x_corte, yref="paper", y=1.04, showarrow=False,
                           text="inicio de pronostico",
                           font=dict(color=COL_MUTED, size=11))

    fig.update_layout(
        height=520, margin=dict(l=10, r=10, t=40, b=10),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COL_TEXT, family="Archivo"),
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.06, xanchor="right", x=1,
                    bgcolor="rgba(0,0,0,0)"),
        xaxis=dict(showgrid=False, linecolor=COL_GRID, tickfont=dict(color=COL_MUTED)),
        yaxis=dict(showgrid=True, gridcolor=COL_GRID, zeroline=False,
                   tickfont=dict(color=COL_MUTED), tickprefix="$", separatethousands=True),
    )
    return fig


def render_grafico(df_real, df_proy, df_proy_plot):
    fig = construir_grafico(df_real, df_proy, df_proy_plot)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
