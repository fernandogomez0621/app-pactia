"""4 tarjetas KPI."""
import math
import pandas as pd
import streamlit as st


def _fmt(x):
    if pd.isna(x): return "\u2014"
    return f"${x:,.0f}"


def _calcular_kpis(df_real, df_proy):
    ultimo_real = df_real["VentaActual"].iloc[-1] if not df_real.empty else float("nan")
    total_proy  = df_proy["VentaActual"].sum()       if not df_proy.empty else float("nan")
    prom_proy   = df_proy["VentaActual"].mean()      if not df_proy.empty else float("nan")

    if not df_real.empty:
        ult_anio = df_real["Fecha"].dt.year.max()
        base_anual = df_real[df_real["Fecha"].dt.year == ult_anio]["VentaActual"].mean()
        if base_anual and not math.isnan(base_anual) and base_anual != 0:
            var_pct = (prom_proy - base_anual) / base_anual * 100
        else:
            var_pct = float("nan")
    else:
        var_pct = float("nan")

    return {"ultimo_real": ultimo_real, "total_proy": total_proy, "prom_proy": prom_proy, "var_pct": var_pct}


def _card(label, valor):
    return f'<div class="kpi-card"><div class="kpi-label">{label}</div><div class="kpi-value">{valor}</div></div>'


def render_kpis(df_real, df_proy):
    kpis = _calcular_kpis(df_real, df_proy)
    if kpis["var_pct"] == kpis["var_pct"]:
        signo = "+" if kpis["var_pct"] >= 0 else ""
        val_var = f"{signo}{kpis['var_pct']:,.1f}%"
    else:
        val_var = "\u2014"

    c1, c2, c3, c4 = st.columns(4)
    with c1: st.markdown(_card("Ultimo real",            _fmt(kpis["ultimo_real"])), unsafe_allow_html=True)
    with c2: st.markdown(_card("\u03a3 Proyeccion 12m",  _fmt(kpis["total_proy"])),  unsafe_allow_html=True)
    with c3: st.markdown(_card("Promedio mensual proy.", _fmt(kpis["prom_proy"])),   unsafe_allow_html=True)
    with c4: st.markdown(_card("\u0394 vs ultimo año",   val_var),                   unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
