"""App de Streamlit: Proyeccion de Ventas por Marca."""
import streamlit as st

from config   import BLOBS_DISPONIBLES, PAGE_CONFIG
from estilos  import aplicar_estilos
from modules.carga       import cargar_con_manejo_de_errores
from modules.filtros     import render_selector_modelo, render_filtros_par, subset_por_par
from modules.encabezado  import render_encabezado
from modules.kpis        import render_kpis
from modules.grafico     import render_grafico
from modules.tabla       import render_tabla_detalle
from modules.componentes import render_componentes_prophet


def main():
    st.set_page_config(**PAGE_CONFIG)
    aplicar_estilos()

    blob_sel = render_selector_modelo(BLOBS_DISPONIBLES)
    df = cargar_con_manejo_de_errores(blob_sel)

    activo_sel, marca_sel = render_filtros_par(df)
    sub, df_real, df_proy, df_proy_plot = subset_por_par(df, activo_sel, marca_sel)

    render_encabezado(sub, activo_sel, marca_sel)
    render_kpis(df_real, df_proy)
    render_grafico(df_real, df_proy, df_proy_plot)
    render_componentes_prophet(sub, df_real)
    render_tabla_detalle(sub)


if __name__ == "__main__":
    main()
