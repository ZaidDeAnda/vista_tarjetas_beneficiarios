# Vista de Tarjetas de Beneficiarios

Aplicación desarrollada en **Streamlit** para consultar, visualizar y descargar registros de tarjetas de beneficiarios desde una base de datos SQL Server.

## Descripción

Este proyecto contiene una aplicación web sencilla para consultar información relacionada con tarjetas de beneficiarios de programas sociales.

La aplicación permite iniciar sesión, consultar registros desde una vista SQL Server y descargar la base consultada en formato CSV. Actualmente muestra dos secciones principales:

- Registro de tarjetas de Programas Sociales.
- Registro de tarjetas de Jefas de Familia.

La información se obtiene desde la vista SQL:

```text
vw_beneficariotarjetas
```

## Funcionalidades principales

- Inicio de sesión con usuario y contraseña.
- Consulta de registros desde SQL Server.
- Visualización de datos en Streamlit.
- Consulta limitada a los primeros 500 registros para vista previa.
- Descarga de la base completa en archivo CSV.
- Separación lógica por tipo de consulta:
  - Programas Sociales.
  - Jefas de Familia.
- Configuración de conexión mediante archivo `config.yml`.
- Filtrado básico para excluir registros sin CURP.

## Archivos principales

```text
.
├── app.py
├── exploration.ipynb
└── utils
    ├── authentication.py
    ├── config.py
    ├── connection.py
    └── data.py
```

## Archivos principales del proyecto

### `app.py`

Aplicación principal de Streamlit.

Contiene la interfaz para:

- Mostrar encabezado institucional.
- Validar acceso mediante usuario y contraseña.
- Consultar registros de tarjetas de Programas Sociales.
- Consultar registros de tarjetas de Jefas de Familia.
- Mostrar los datos en tablas interactivas.
- Descargar la información en CSV.

La aplicación llama a:

```python
read_data("ps", "partial")
read_data("jf", "partial")
```

para mostrar vistas previas de la información.

### `utils/authentication.py`

Contiene la lógica de autenticación básica.

Actualmente define los usuarios directamente en el código mediante un diccionario:

```python
user_dict = {
    "proteccionsocial": "123456789",
    "sistemas": "planeacion"
}
```

Si el usuario y contraseña coinciden, se permite el acceso a la aplicación.

### `utils/config.py`

Contiene la clase `Config`, encargada de leer el archivo de configuración:

```text
config.yml
```

Este archivo debe estar en la raíz del proyecto.

### `utils/connection.py`

Contiene las funciones de conexión y consulta a SQL Server.

La función principal es:

```python
read_data_from_sql(table, selection)
```

Esta función:

1. Lee las credenciales desde `config.yml`.
2. Crea una conexión SQL Server con SQLAlchemy.
3. Consulta la vista `vw_beneficariotarjetas`.
4. Si la selección es `partial`, limita la consulta a `TOP 500`.
5. Devuelve el resultado como DataFrame de Pandas.

### `utils/data.py`

Contiene funciones auxiliares para:

- Leer información desde SQL Server.
- Eliminar registros sin CURP.
- Generar descarga automática en CSV.
- Crear el archivo descargable para beneficiarios.

### `exploration.ipynb`

Notebook de exploración utilizado para pruebas, análisis o desarrollo inicial de consultas.

## Requisitos

Para ejecutar el proyecto se recomienda contar con Python 3.8 o superior.

Instala las dependencias principales con:

```bash
pip install streamlit pandas sqlalchemy pyyaml pyodbc
```

También es necesario contar con un driver compatible para conectarse a SQL Server, por ejemplo:

```text
ODBC Driver 17 for SQL Server
```

o

```text
ODBC Driver 18 for SQL Server
```

## Configuración requerida

Para que el proyecto funcione correctamente, es necesario crear un archivo llamado:

```text
config.yml
```

en la raíz del repositorio.

Este archivo debe contener las credenciales de conexión a SQL Server para las secciones `ps` y `jf`.

## Formato requerido de `config.yml`

```yaml
ps:
  USERNAME: "TU_USUARIO_SQL"
  PASSWORD: "TU_PASSWORD_SQL"
  SERVER: "TU_SERVIDOR_SQL"
  DATABASE: "TU_BASE_DE_DATOS"
  DRIVER: "TU_DRIVER_SQL"

jf:
  USERNAME: "TU_USUARIO_SQL"
  PASSWORD: "TU_PASSWORD_SQL"
  SERVER: "TU_SERVIDOR_SQL"
  DATABASE: "TU_BASE_DE_DATOS"
  DRIVER: "TU_DRIVER_SQL"
```

## Ejemplo de `config.yml`

```yaml
ps:
  USERNAME: "usuario_sql"
  PASSWORD: "password_sql"
  SERVER: "servidor.database.windows.net"
  DATABASE: "base_datos_programas"
  DRIVER: "ODBC Driver 17 for SQL Server"

jf:
  USERNAME: "usuario_sql"
  PASSWORD: "password_sql"
  SERVER: "servidor.database.windows.net"
  DATABASE: "base_datos_jefas"
  DRIVER: "ODBC Driver 17 for SQL Server"
```

La conexión se construye internamente con el siguiente formato:

```python
mssql://{USERNAME}:{PASSWORD}@{SERVER}/{DATABASE}?driver={DRIVER}
```

## Ejecución

Para ejecutar la aplicación localmente:

```bash
streamlit run app.py
```

Después de ejecutar el comando, Streamlit abrirá la aplicación en el navegador.

## Uso esperado

1. Crear el archivo `config.yml` con las credenciales SQL Server.
2. Instalar las dependencias del proyecto.
3. Verificar que el driver de SQL Server esté instalado.
4. Ejecutar la aplicación con Streamlit.
5. Iniciar sesión con usuario y contraseña.
6. Consultar la tabla de tarjetas de Programas Sociales.
7. Consultar la tabla de tarjetas de Jefas de Familia.
8. Descargar la base correspondiente en CSV.

## Vista SQL esperada

El proyecto espera que exista la siguiente vista en la base de datos configurada:

```text
vw_beneficariotarjetas
```

La aplicación realiza la consulta:

```sql
SELECT TOP 500 *
FROM vw_beneficariotarjetas
```

para la vista previa.

Para la descarga completa, realiza:

```sql
SELECT *
FROM vw_beneficariotarjetas
```

## Filtro aplicado

Después de consultar la información, la aplicación elimina registros donde el campo `CURP` esté vacío o sea nulo.

```python
filtered_df = df.loc[df["CURP"].notna()]
```

## Descarga de archivos

La aplicación permite descargar la base consultada como archivo CSV.

Los nombres de salida son:

```text
beneficiarios_ps.csv
beneficiarios_jf.csv
```

según la sección consultada.


## Consideraciones sobre rutas locales

El archivo `app.py` intenta cargar una imagen institucional desde una ruta local de Windows:

```python
c:NL/auxiliar/sii.png
```

Para ejecutar el proyecto en otra computadora, se recomienda cambiar esta ruta por una ruta relativa dentro del repositorio.

Ejemplo recomendado:

```python
col1.image("assets/sii.png", width=300)
```

y guardar la imagen en:

```text
assets/sii.png
```

## Posibles mejoras

- Agregar archivo `requirements.txt`.
- Agregar archivo `.gitignore`.
- Agregar `config.example.yml`.
- Mover credenciales de usuarios a MongoDB, SQL Server o variables de entorno.
- Parametrizar la vista SQL consultada.
- Agregar filtros por municipio, programa, fecha o estatus.
- Mostrar métricas resumen antes de la tabla.
- Mejorar el manejo de errores de conexión.
- Corregir la ruta local de la imagen institucional.
- Agregar paginación o filtros antes de cargar todos los datos.
- Agregar descarga en Excel.
- Documentar las columnas esperadas de `vw_beneficariotarjetas`.

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- SQLAlchemy
- SQL Server
- PyODBC
- YAML

## Objetivo del proyecto

Facilitar la consulta y descarga de registros de tarjetas de beneficiarios desde una base institucional SQL Server, mediante una interfaz web sencilla y protegida con autenticación básica.

## Estado del proyecto

Proyecto en desarrollo para uso interno en actividades de consulta, validación y descarga de registros de tarjetas de beneficiarios.