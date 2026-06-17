"""Carga del Excel desde Azure Blob Storage, cacheada."""
from io import BytesIO

import pandas as pd
import streamlit as st
from azure.storage.blob import BlobServiceClient

from config import MESES_ES, AZURE_CONNECTION_STRING, AZURE_CONTAINER


@st.cache_resource(show_spinner=False)
def _get_container_client():
    servicio = BlobServiceClient.from_connection_string(AZURE_CONNECTION_STRING)
    return servicio.get_container_client(AZURE_CONTAINER)


# TTL = cuanto tiempo (en segundos) se conserva el Excel en memoria antes de
# volver a leerlo del contenedor automaticamente. 600 = 10 minutos.
TTL_CACHE = 600


@st.cache_data(ttl=TTL_CACHE, show_spinner="Descargando datos desde Azure...")
def _descargar_blob(nombre_blob: str) -> bytes:
    cliente = _get_container_client()
    return cliente.download_blob(nombre_blob).readall()


@st.cache_data(ttl=TTL_CACHE, show_spinner="Cargando datos...")
def cargar_datos(nombre_blob: str) -> pd.DataFrame:
    contenido = _descargar_blob(nombre_blob)
    buffer = BytesIO(contenido)

    try:
        df = pd.read_excel(buffer, sheet_name="Consolidado")
    except (ValueError, KeyError):
        buffer.seek(0)
        df = pd.read_excel(buffer)

    df["AnoMes"]      = df["AnoMes"].astype(str).str.replace(r"\.0$", "", regex=True)
    df["Fecha"]       = pd.to_datetime(df["AnoMes"], format="%Y%m")
    df["VentaActual"] = pd.to_numeric(df["VentaActual"], errors="coerce")
    df["EtiquetaMes"] = df["Fecha"].dt.month.map(MESES_ES) + " " + df["Fecha"].dt.year.astype(str)

    return df.sort_values(["NombreActivo", "NombreMarca", "Fecha"])


def cargar_con_manejo_de_errores(nombre_blob: str) -> pd.DataFrame:
    try:
        return cargar_datos(nombre_blob)
    except Exception as e:
        st.error(
            f"No se pudo cargar **{nombre_blob}** desde el contenedor "
            f"**{AZURE_CONTAINER}**.\n\nDetalle: {e}"
        )
        st.stop()


def refrescar_datos():
    """Limpia el caché para que la app vuelva a leer los Excel del contenedor."""
    cargar_datos.clear()
    _descargar_blob.clear()
