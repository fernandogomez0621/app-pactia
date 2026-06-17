"""Configuracion global de la app: origen de datos (Azure Blob), paleta, constantes."""
import os

# Carga el archivo .env (solo en local). En Azure las variables ya vienen del
# App Service, asi que esto no estorba. Si no esta instalado python-dotenv,
# simplemente se ignora.
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


def _get(clave: str, defecto: str = "") -> str:
    """Lee primero de variables de entorno (Azure App Service), luego de
    st.secrets si existe un secrets.toml (local), y por ultimo el defecto."""
    # 1) Variable de entorno (lo que usamos en Azure App Service)
    valor = os.environ.get(clave)
    if valor:
        return valor

    # 2) st.secrets, protegido: si no hay secrets.toml, Streamlit lanza
    #    StreamlitSecretNotFoundError al consultarlo, asi que lo ignoramos.
    try:
        import streamlit as st
        if clave in st.secrets:
            return str(st.secrets[clave])
    except Exception:
        pass

    # 3) Defecto
    return defecto


# ------------------------------------------------------------------
# Azure Blob Storage
# ------------------------------------------------------------------
# IMPORTANTE: no dejes la clave escrita aqui en GitHub.
# Configurala en .streamlit/secrets.toml (local) o en los "Secrets"
# de Streamlit Cloud con la variable AZURE_STORAGE_CONNECTION_STRING.
AZURE_CONNECTION_STRING = _get("AZURE_STORAGE_CONNECTION_STRING", "")

AZURE_CONTAINER = _get("AZURE_CONTAINER", "datos")

# Modelos disponibles -> ruta del blob dentro del contenedor.
# La clave es la etiqueta que ve el usuario en el selector.
BLOBS_DISPONIBLES = {
    "ensamble": "ModelosML/Output/Venta Real y Proyectada 2026.xlsx",
    "Prophet":  "ModelosML/Output/Venta Real y Proyectada Prophet 2026.xlsx",
}

PAGE_CONFIG = {
    "page_title":            "Proyeccion de Ventas por Marca",
    "page_icon":             "\u25c6",
    "layout":                "wide",
    "initial_sidebar_state": "expanded",
}

COL_BG    = "#12100E"
COL_PANEL = "#1B1815"
COL_TEXT  = "#EDE6DA"
COL_MUTED = "#9A8F7E"
COL_REAL  = "#E8C26B"
COL_PROY  = "#D9603B"
COL_GRID  = "#2A2622"

MESES_ES = {
    1: "Ene", 2: "Feb",  3: "Mar", 4: "Abr",  5: "May",  6: "Jun",
    7: "Jul", 8: "Ago",  9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic",
}
