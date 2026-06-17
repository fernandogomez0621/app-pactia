"""Encabezado."""
import streamlit as st
import pandas as pd


def render_encabezado(sub: pd.DataFrame, activo: str, marca: str):
    if "Categoria" in sub and sub["Categoria"].notna().any():
        categoria = sub["Categoria"].dropna().iloc[0]
    else:
        categoria = "\u2014"

    if "SubCategoria" in sub and sub["SubCategoria"].notna().any():
        subcategoria = sub["SubCategoria"].dropna().iloc[0]
    else:
        subcategoria = "\u2014"

    st.markdown(f'<div class="titulo-display">{marca}</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="subtitulo">{activo} &nbsp;\u00b7&nbsp; {categoria} / {subcategoria}</div>',
        unsafe_allow_html=True,
    )
