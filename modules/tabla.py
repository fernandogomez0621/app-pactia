"""Tabla expandible."""
import pandas as pd
import streamlit as st


def render_tabla_detalle(sub):
    with st.expander("Ver datos en detalle"):
        tabla = sub[["EtiquetaMes", "VentaActual", "Tipo"]].rename(
            columns={"EtiquetaMes": "Mes", "VentaActual": "Venta", "Tipo": "Origen"}
        )
        tabla["Venta"]  = tabla["Venta"].map(lambda x: f"${x:,.0f}" if pd.notna(x) else "\u2014")
        tabla["Origen"] = tabla["Origen"].map({"real": "Historico", "proy": "Pronostico"})
        st.dataframe(tabla, use_container_width=True, hide_index=True)
