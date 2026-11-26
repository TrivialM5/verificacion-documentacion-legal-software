# Sistema de Verificación de Documentación Legal para Software

Aplicación web local para registrar proyectos de software y verificar el estado de su documentación legal asociada. Permite gestionar un catálogo configurable, marcar documentos como disponibles, pendientes o no aplicables, adjuntar PDFs opcionales y visualizar progreso.

## Finalidad académica y alcance

- Proyecto de **finalidad académica** para demostrar organización y verificación documental en proyectos de software.
- Contexto de referencia: **Colombia**, sin precargar obligaciones legales ni referencias normativas inventadas.
- **Uso local, monousuario, sin autenticación**.
- Marcar documentos o adjuntar archivos PDF **no certifica por sí solo cumplimiento legal** ni sustituye una revisión profesional.
- Las referencias normativas solo deben mostrarse como verificadas cuando hayan sido cargadas/validadas por el usuario. Las pendientes se identifican claramente.
- Puede cargar datos de ejemplo **demostrativos** en el primer arranque, claramente identificados como tales; no deben interpretarse como obligación legal.

## Funcionalidades

- Registro y consulta de proyectos de software (nombre y descripción obligatorios).
- Catálogo configurable de tipos de documentos legales (nombre, descripción, categoría, finalidad, referencia normativa y estado de verificación).
- Checklist por proyecto con estados: `disponible`, `pendiente`, `no aplicable`.
- Cálculo de completitud: `(documentos disponibles / documentos aplicables) * 100`, excluyendo no aplicables.
- Si no existen documentos aplicables, muestra: **"Sin documentos aplicables"**.
- Resumen de documentos pendientes.
- Adjuntos PDF opcionales: máximo 10 MB, almacenamiento local con nombre interno único, validación de contenido y hash SHA-256.

## Arquitectura

Arquitectura de tres capas:

- **Presentación**: rutas Flask, plantillas HTML, CSS y JavaScript (`app/presentacion`).
- **Negocio**: reglas de validación, cálculo y manejo de adjuntos (`app/negocio`).
- **Datos**: modelos y acceso a persistencia SQLite con SQLAlchemy (`app/datos`).

## Requisitos

- Windows con Python 3.11+ recomendado (probado con Python 3.13 en entorno de desarrollo).
- `pip`.
- Git (opcional, para clonar el repositorio).

## Instalación y ejecución en Windows

> Antes de ejecutar comandos, sitúate en la carpeta raíz del proyecto (por ejemplo, la carpeta clonada o descargada).

### Opción A: PowerShell

```powershell
# Ubícate en la carpeta del proyecto
# cd <RUTA_DEL_PROYECTO>

# Crear entorno virtual
python -m venv .venv

# Instalar dependencias (sin activar el entorno)
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# Ejecutar la aplicación (debug desactivado por defecto)
.\.venv\Scripts\python.exe run.py
```

Para activar debug **solo en desarrollo local**:

```powershell
$env:FLASK_DEBUG="1"
.\.venv\Scripts\python.exe run.py
```

### Opción B: CMD

```bat
:: Ubícate en la carpeta del proyecto
:: cd <RUTA_DEL_PROYECTO>

:: Crear entorno virtual
python -m venv .venv

:: Instalar dependencias (sin activar el entorno)
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

:: Ejecutar la aplicación (debug desactivado por defecto)
.\.venv\Scripts\python.exe run.py
```

Para activar debug **solo en desarrollo local**:

```bat
set FLASK_DEBUG=1
.\.venv\Scripts\python.exe run.py
```

Abrir en el navegador: `http://127.0.0.1:5000`

## Variables de entorno

La aplicación lee variables de entorno del sistema; **no carga automáticamente archivos `.env`**. Usa `.env.example` como referencia de nombres y valores de ejemplo (sin secretos reales).

| Variable | Uso | Comportamiento |
|---|---|---|
| `SECRET_KEY` | Clave de Flask para sesiones/firmas. | Si no se define, la app usa un valor de desarrollo local solo para facilitar ejecución local. **Fuera de entorno local se requiere una clave fuerte definida por entorno**. |
| `DATABASE_URL` | URL de base de datos SQLAlchemy. | Opcional. Si se omite, usa SQLite local en `instance/app.db`. |
| `FLASK_DEBUG` | Activa modo debug de Flask. | Desactivado por defecto. Usar `1`, `true`, `yes` u `on` solo en desarrollo local. |

Ejemplos temporales:

```powershell
$env:SECRET_KEY="clave-fuerte-aqui"
$env:DATABASE_URL="sqlite:///ruta/a/tu/app.db"
$env:FLASK_DEBUG="1"
```

```bat
set SECRET_KEY=clave-fuerte-aqui
set DATABASE_URL=sqlite:///ruta/a/tu/app.db
set FLASK_DEBUG=1
```

## Base de datos y datos demostrativos

- Al iniciar la aplicación, si no existen tablas, SQLAlchemy las crea automáticamente (`db.create_all()`).
- La base SQLite local por defecto se guarda en `instance/app.db`.
- En ejecución normal (no pruebas), si la base está vacía, se cargan datos **demostrativos** claramente identificados como tales. No representan obligaciones legales ni casos reales.
- Los directorios locales `instance/` y `storage/uploads/` se crean si no existen.

## Ejecución de pruebas

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

```bat
.\.venv\Scripts\python.exe -m pytest -q
```

## Adjuntos

- Solo se aceptan archivos PDF.
- Tamaño máximo: **10 MB**.
- Se valida extensión, MIME declarado y firma de contenido PDF (`%PDF-`).
- Los archivos se almacenan localmente en `storage/uploads/` con nombre interno único.
- Se guarda hash SHA-256 y metadatos en SQLite.
- La descarga solo permite rutas dentro del directorio configurado de adjuntos.
- Al reemplazar un adjunto, se elimina el archivo anterior si la operación de metadatos finaliza correctamente.
- Si falla el guardado de metadatos, se intenta eliminar el archivo recién escrito para evitar huérfanos.
- Los adjuntos son evidencia documental opcional y **no constituyen prueba automática de cumplimiento legal**.

## Estructura principal

```text
app/
  datos/          # Modelos, base de datos, repositorios
  negocio/        # Servicios y reglas de negocio
  presentacion/   # Rutas, templates, estáticos
instance/         # Base SQLite local
storage/uploads/  # PDFs adjuntos locales
tests/            # Pruebas automatizadas
run.py            # Punto de entrada
```

## Datos de ejemplo

Al iniciar por primera vez, la app puede cargar datos demostrativos claramente identificados como tales. Estos datos no representan asesoría legal ni obligaciones normativas.
