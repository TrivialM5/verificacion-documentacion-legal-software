# Propuesta

## Por qué

Los equipos que desarrollan software necesitan verificar qué documentación legal tienen disponible para cada proyecto, pero suelen hacerlo de forma manual, dispersa y sin visibilidad clara del estado. Se requiere una aplicación web local, en español, que permita registrar proyectos y controlar el estado de su documentación legal sin asumir obligaciones ni referencias normativas no validadas.

## Qué cambia

- Se introduce una aplicación web local para un único usuario, sin autenticación, orientada a la verificación de documentación legal de proyectos de software.
- Se permitirá registrar y gestionar proyectos de software.
- Se implementará un catálogo configurable de tipos de documentos legales, administrable desde la aplicación, sin contenido legal predefinido inventado.
- Se permitirá marcar por proyecto cada documento como `disponible`, `pendiente` o `no aplicable`, con adjunto opcional de archivo PDF.
- Se mostrará el porcentaje de documentación completada y un resumen de documentos pendientes por proyecto.
- Se mostrará información del documento (nombre, descripción, categoría, finalidad) y referencia normativa solo cuando esté verificada; las referencias pendientes se identificarán claramente.
- Se almacenarán metadatos en SQLite y archivos adjuntos localmente; un adjunto no se considerará prueba automática de cumplimiento legal.

## Capacidades

### Nuevas capacidades

- `gestion-proyectos-software`: Registro y consulta de proyectos de software para asociar su verificación documental.
- `catalogo-documentos-legales`: Administración de un catálogo configurable de tipos de documentos legales, con campos informativos y referencias normativas verificadas o pendientes.
- `verificacion-documentacion-proyecto`: Verificación por proyecto del estado documental, adjuntos PDF opcionales, progreso de completitud y resumen de pendientes.

### Capacidades modificadas

- Ninguna. No existen especificaciones previas en `openspec/specs/`.

## Impacto

- **Código afectado**: Nueva aplicación; no hay código de aplicación existente en el repositorio.
- **Stack técnico propuesto**: Python con Flask, SQLite, HTML, CSS y JavaScript.
- **Arquitectura**: Tres capas (presentación, negocio, datos) para separar interfaz, reglas de verificación y persistencia.
- **Persistencia**: Base de datos SQLite local para proyectos, catálogo, estados y metadatos de archivos; almacenamiento local del sistema de archivos para PDFs adjuntos.
- **Interfaz**: UI web moderna, limpia, responsiva y fácil de usar, en español.
- **Riesgo/validación jurídica**: El catálogo inicial no incluirá obligaciones legales ni referencias normativas inventadas. Las referencias normativas, su aplicabilidad por jurisdicción/proyecto y cualquier contenido legal precargado requieren validación jurídica antes de usarse en producción.
- **Supuestos**: Primera versión local y monousuario; no se incluye autenticación, multiusuario, control de versiones de documentos ni validación automática de cumplimiento legal.
