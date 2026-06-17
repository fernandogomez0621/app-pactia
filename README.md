# Proyeccion de Ventas por Marca

App de Streamlit que muestra ventas reales y proyectadas por activo y marca.
Los datos se leen directamente desde **Azure Blob Storage** (contenedor `datos`).

## Origen de datos

Contenedor `datos`, carpeta `ModelosML/Output/`:

- `Venta Real y Proyectada 2026.xlsx`  -> modelo **ensamble**
- `Venta Real y Proyectada Prophet 2026.xlsx` -> modelo **Prophet**

## Ejecutar en LOCAL

1. (Opcional pero recomendado) crea un entorno virtual:

   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Mac/Linux:
   source .venv/bin/activate
   ```

2. Instala dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. La cadena de conexion se lee del archivo **`.env`** que esta en la raiz del
   proyecto. Si necesitas cambiar la clave o el contenedor, edita ese archivo:

   ```
   AZURE_STORAGE_CONNECTION_STRING=DefaultEndpointsProtocol=https;AccountName=...;AccountKey=...;EndpointSuffix=core.windows.net
   AZURE_CONTAINER=datos
   ```

   (Hay un `.env.example` de referencia. El `.env` NO se sube a GitHub.)

4. Corre la app:

   ```bash
   streamlit run app.py
   ```

   Se abre en el navegador en http://localhost:8501

## Desplegar en Azure App Service

En Azure NO se usa el `.env`. Se configura la misma variable
`AZURE_STORAGE_CONNECTION_STRING` en **Environment variables** del App Service,
y como Startup command:

```
python -m streamlit run app.py --server.port 8000 --server.address 0.0.0.0
```

## Prioridad de configuracion

La app busca la cadena de conexion en este orden:
1. Variables de entorno (incluye lo que carga el `.env` en local y lo del App Service en Azure)
2. `.streamlit/secrets.toml` (si existe)
3. Valor por defecto incluido en `config.py`
