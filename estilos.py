"""CSS personalizado."""
import streamlit as st
from config import COL_BG, COL_PANEL, COL_TEXT, COL_MUTED, COL_REAL, COL_PROY, COL_GRID


def aplicar_estilos():
    st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,900&family=Archivo:wght@400;500;600&display=swap');

    .stApp {{
        background: radial-gradient(1200px 600px at 80% -10%, #1F1B16 0%, transparent 60%), {COL_BG};
        color: {COL_TEXT};
    }}
    section[data-testid="stSidebar"] > div {{
        background: {COL_PANEL};
        border-right: 1px solid {COL_GRID};
    }}
    h1, h2, h3 {{ font-family: 'Fraunces', serif; letter-spacing: -0.01em; }}
    .stApp, p, label, span, div {{ font-family: 'Archivo', sans-serif; }}

    .titulo-display {{
        font-family: 'Fraunces', serif; font-weight: 900; font-size: 2.6rem;
        line-height: 1.02; margin: 0 0 0.2rem 0;
        background: linear-gradient(92deg, {COL_REAL} 0%, {COL_PROY} 120%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }}
    .subtitulo {{ color: {COL_MUTED}; font-size: 0.95rem; margin-bottom: 1.4rem; max-width: 60ch; }}
    .kpi-card {{
        background: {COL_PANEL}; border: 1px solid {COL_GRID};
        border-radius: 14px; padding: 1.0rem 1.2rem; height: 100%;
    }}
    .kpi-label {{
        color: {COL_MUTED}; font-size: 0.72rem;
        text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 0.35rem;
    }}
    .kpi-value {{ font-family: 'Fraunces', serif; font-weight: 600; font-size: 1.7rem; line-height: 1; }}
    .badge {{
        display: inline-block; padding: 0.15rem 0.6rem; border-radius: 999px;
        font-size: 0.72rem; letter-spacing: 0.08em; text-transform: uppercase;
        border: 1px solid {COL_GRID}; color: {COL_MUTED};
    }}
    .sidebar-titulo {{
        font-family: 'Fraunces', serif; font-weight: 600; font-size: 1.15rem;
        margin: 0.2rem 0 1.0rem 0; color: {COL_TEXT};
    }}
    [data-testid="stMetricValue"] {{ font-family: 'Fraunces', serif; }}
    .footnote {{ color: {COL_MUTED}; font-size: 0.8rem; margin-top: 0.8rem; }}
</style>
""", unsafe_allow_html=True)
