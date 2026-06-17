"""Sidebar y subset por par."""
import pandas as pd
import streamlit as st

from modules.carga import refrescar_datos


def render_selector_modelo(opciones_blob: dict) -> str:
    """Devuelve el nombre del blob del modelo elegido."""
    with st.sidebar:
        st.markdown('<div class="sidebar-titulo">\u25c6 Filtros</div>', unsafe_allow_html=True)

        if st.button("\U0001F504 Actualizar datos", use_container_width=True,
                     help="Vuelve a leer los Excel del contenedor (usa esto si los reemplazaste)."):
            refrescar_datos()
            st.toast("Datos actualizados desde el contenedor.")
            st.rerun()

        if not opciones_blob:
            st.error("No hay modelos configurados. Revisa BLOBS_DISPONIBLES en config.py.")
            st.stop()

        if len(opciones_blob) == 1:
            nombre_unico = list(opciones_blob.keys())[0]
            st.caption(f"Fuente: {nombre_unico}")
            return opciones_blob[nombre_unico]

        elegido = st.selectbox("Modelo de proyeccion", list(opciones_blob.keys()), index=0)
        return opciones_blob[elegido]


def render_filtros_par(df: pd.DataFrame):
    with st.sidebar:
        activos = sorted(df["NombreActivo"].dropna().unique().tolist())
        activo_sel = st.selectbox("Activo (centro comercial)", activos, index=0)
        marcas = sorted(df.loc[df["NombreActivo"] == activo_sel, "NombreMarca"].dropna().unique().tolist())
        marca_sel = st.selectbox("Marca", marcas, index=0)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<span class="badge">Historico</span>&nbsp;&nbsp;<span class="badge">Pronostico 12m</span>', unsafe_allow_html=True)
        st.markdown('<p class="footnote">El pronostico es el promedio de los 3 mejores modelos (ensamble) o un Prophet reentrenado con la serie completa (con IC 95%).</p>', unsafe_allow_html=True)

    return activo_sel, marca_sel


def subset_por_par(df: pd.DataFrame, activo: str, marca: str):
    sub = df[(df["NombreActivo"] == activo) & (df["NombreMarca"] == marca)].copy().sort_values("Fecha")
    df_real = sub[sub["Tipo"] == "real"].copy()
    df_proy = sub[sub["Tipo"] == "proy"].copy()

    if not df_real.empty and not df_proy.empty:
        puente = df_real.iloc[[-1]].copy()
        df_proy_plot = pd.concat([puente, df_proy], ignore_index=True)
    else:
        df_proy_plot = df_proy

    return sub, df_real, df_proy, df_proy_plot
