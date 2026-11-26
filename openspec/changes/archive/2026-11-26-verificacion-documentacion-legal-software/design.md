# Diseño

## Contexto

El repositorio no contiene código de aplicación; solo la estructura OpenSpec. La propuesta (`proposal.md - Por qué/Qué cambia`) define una primera versión local, monousuario y en español para verificar documentación legal de proyectos de software. Restricciones clave: no inventar obligaciones legales ni referencias normativas; catálogo configurable; adjuntos PDF opcionales con almacenamiento local; stack Python + Flask + SQLite + HTML/CSS/JS; arquitectura de tres capas.

## Objetivos / No objetivos

**Objetivos:**
- Definir una arquitectura simple de tres capas para una app web local monousuario.
- Soportar proyectos, catálogo configurable, estados por documento, progreso, pendientes y adjuntos PDF.
- Hacer explícitas las reglas verificables de cálculo y validación.
- Separar contenido legal verificable de contenido pendiente de validación.

**No objetivos:**
- Autenticación, multiusuario, roles o despliegue multiinstancia.
- Asesoría legal automatizada, validación automática de cumplimiento o interpretación normativa.
- Precargar un catálogo legal con obligaciones/referencias no validadas.
- OCR, firma digital, versionado avanzado de documentos o flujos de aprobación.

## Decisiones

### 1. Arquitectura de tres capas en Flask
- **Decisión**: Organizar la solución en Presentación (templates HTML, CSS, JS), Negocio (servicios/reglas de verificación y validación) y Datos (repositorios SQLite y almacenamiento de archivos).
- **Racional**: Cumple el requisito explícito, mantiene reglas de cálculo/validación fuera de rutas y facilita pruebas.
- **Alternativas**: Flask monolítico en rutas (más rápido, pero mezcla responsabilidades); FastAPI/SPA (más complejo para alcance local inicial).

### 2. Modelo de datos relacional en SQLite
- **Decisión**: Usar tablas para `projects`, `document_types`, `project_document_status`, y `attachments`/metadatos. El catálogo será independiente del proyecto; el estado se materializa por relación proyecto-documento.
- **Racional**: SQLite es local, simple y adecuado para monousuario; permite integridad referencial y consultas de progreso.
- **Alternativas**: JSON en archivos (frágil ante concurrencia/consultas); ORM pesado (innecesario en v1, pero SQLAlchemy podría evaluarse en implementación).

### 3. Catálogo configurable sin contenido legal inventado
- **Decisión**: El sistema no sembrará referencias normativas ni obligaciones. Cada tipo documental tendrá campos descriptivos y un campo/estado de referencia normativa con indicador `verificada`/`pendiente`.
- **Racional**: Cumple la restricción legal del usuario y evita riesgo de información falsa.
- **Alternativas**: Precargar catálogo base (rechazado sin validación jurídica); bloquear creación sin referencia (rechazado porque impide captura inicial).

### 4. Regla de completitud verificable
- **Decisión**: `porcentaje = (documentos_disponibles / documentos_aplicables) * 100`, donde documentos aplicables excluyen `no aplicable`. Si no hay aplicables, mostrar `N/A` o `0%` con etiqueta “Sin documentos aplicables”.
- **Racional**: Evita penalizar documentos marcados como no aplicables y define comportamiento ante división por cero.
- **Alternativas**: Contar todos los documentos (distorsiona el avance); exigir catálogo mínimo (agrega supuesto innecesario). **Requiere confirmación de negocio/jurídica**: si “no aplicable” debe excluirse siempre.

### 5. Adjuntos PDF como evidencia opcional
- **Decisión**: Permitir un PDF opcional por documento-proyecto. Guardar archivo en directorio local gestionado por la app y metadatos en SQLite (nombre original, ruta relativa, tamaño, MIME, hash opcional, fecha). Validar extensión/MIME y tamaño máximo configurable.
- **Racional**: Cumple requisito de evidencia opcional y trazabilidad básica sin convertir el adjunto en prueba de cumplimiento.
- **Alternativas**: Guardar BLOB en SQLite (simplifica backup, pero crece DB); permitir múltiples formatos (amplía superficie de validación).

### 6. UI responsiva en español con avisos claros
- **Decisión**: Interfaz server-rendered con Flask/Jinja + JS progresivo para interacciones de estado/progreso; estilos CSS responsivos. Todos los textos visibles en español. Mostrar avisos visibles: “Referencia pendiente de validación” y “El adjunto no constituye prueba automática de cumplimiento legal”.
- **Racional**: Alineado al stack solicitado y al bajo alcance; facilita accesibilidad y claridad.
- **Alternativas**: SPA React/Vue (excesivo para v1 local); UI solo desktop (incumple responsividad).

## Riesgos / Compensaciones

- [Catálogo vacío puede percibirse incompleto] → Mitigación: UX clara para crear/administrar documentos; documentar que el contenido requiere validación.
- [Referencia normativa incorrecta o desactualizada] → Mitigación: campo de estado de verificación, edición por usuario, sin precarga inventada; validación jurídica externa requerida.
- [“No aplicable” mal usado altera el porcentaje] → Mitigación: regla explícita en UI/spec; registrar estado y permitir cambio; validar regla con negocio/jurídica.
- [Archivos PDF maliciosos o grandes] → Mitigación: aceptar solo PDF, validar tamaño/MIME, almacenar fuera de rutas estáticas públicas, nombre de archivo saneado.
- [Pérdida de consistencia entre archivo y metadatos] → Mitigación: operaciones de guardado/borrado transaccionales a nivel de servicio donde sea posible; registro de metadatos y manejo de errores.
- [Alcance local limita evolución] → Mitigación: capas y repositorios permiten migrar a auth/multiusuario en versiones futuras.

## Plan de migración

- No aplica migración de sistema previo: repositorio sin aplicación existente.
- Implementación futura deberá crear esquema SQLite, directorio local de adjuntos y configuración inicial.
- Rollback de implementación futura: conservar respaldo de DB SQLite y carpeta de adjuntos antes de cambios destructivos.

## Decisiones / Requisitos pendientes de validación

- **Jurídico**: Jurisdicción aplicable, listado inicial de tipos documentales, texto/fuente de referencias normativas y criterios de “verificada”.
- **Negocio/Jurídico**: Regla final para excluir `no aplicable` del porcentaje y tratamiento cuando no hay documentos aplicables.
- **Producto**: Campos mínimos obligatorios del proyecto y del documento; tamaño máximo de PDF; política de reemplazo/eliminación de adjuntos.
- **Técnico**: Uso de SQLAlchemy o SQLite directo; estrategia de hash de archivos; estructura exacta de directorios.
