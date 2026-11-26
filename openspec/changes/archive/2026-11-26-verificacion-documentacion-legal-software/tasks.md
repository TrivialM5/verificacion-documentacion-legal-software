# Tareas

## 1. Base del proyecto y persistencia

- [x] 1.1 Crear la estructura base de la aplicación Flask con separación en capas de presentación, negocio y datos, y verificar que la app arranca localmente con una página inicial en español.
- [x] 1.2 Definir el esquema SQLite para proyectos, catálogo de documentos, estados por proyecto-documento y metadatos de adjuntos, y verificar la creación de tablas con pruebas o script de inicialización.
- [x] 1.3 Implementar configuración local para base de datos y directorio de adjuntos, y verificar que rutas inexistentes se crean o se reportan con error claro.

## 2. Gestión de proyectos

- [x] 2.1 Implementar el registro y listado de proyectos en la capa de negocio/datos, y verificar con pruebas que el nombre es obligatorio y que los proyectos se persisten en SQLite.
- [x] 2.2 Crear la interfaz en español para alta y consulta de proyectos, y verificar manualmente que el estado vacío y la validación de nombre se muestran correctamente.
- [x] 2.3 Documentar en el README o guía local cómo ejecutar la app y registrar un proyecto, y verificar que los pasos descritos funcionan en entorno local.

## 3. Catálogo configurable de documentos legales

- [x] 3.1 Implementar CRUD del catálogo de tipos documentales con campos nombre, descripción, categoría, finalidad y referencia normativa/estado de verificación, y verificar con pruebas la persistencia y edición.
- [x] 3.2 Implementar la regla de no inventar referencias normativas mostrando “Referencia pendiente de validación” cuando no haya referencia verificada, y verificar con pruebas/UI que no se renderiza texto normativo ficticio.
- [x] 3.3 Crear la interfaz de administración del catálogo en español y verificar manualmente que una instalación nueva no muestra obligaciones ni referencias precargadas inventadas.

## 4. Verificación documental por proyecto

- [x] 4.1 Implementar la asignación/visualización del checklist por proyecto con estados `disponible`, `pendiente` y `no aplicable`, y verificar con pruebas que solo se aceptan estados válidos.
- [x] 4.2 Implementar el cálculo de porcentaje de completitud excluyendo `no aplicable` y el manejo de cero documentos aplicables, y verificar con pruebas unitarias los casos límite.
- [x] 4.3 Implementar el resumen de documentos pendientes y la vista de detalle por documento, y verificar manualmente que el resumen se actualiza tras cambios de estado.
- [x] 4.4 Crear la interfaz responsiva de verificación con indicadores claros de estado, progreso y pendientes, y verificar en viewport móvil/escritorio que la información sea legible y usable. Evidencia: revisión manual responsiva en escritorio y móvil reportada por el usuario.

## 5. Adjuntos PDF y avisos legales

- [x] 5.1 Implementar carga opcional de PDF por documento-proyecto con validación de tipo/tamaño, almacenamiento local y metadatos en SQLite, y verificar con pruebas que archivos no PDF son rechazados.
- [x] 5.2 Implementar visualización/descarga controlada del adjunto y aviso visible “El adjunto no constituye prueba automática de cumplimiento legal”, y verificar manualmente la presencia del aviso.
- [x] 5.3 Añadir pruebas de servicio/integración para la relación archivo-metadatos y documentar la política de adjuntos, y verificar que eliminación o fallo de guardado no deja referencias inconsistentes.

## 6. Verificación integral

- [x] 6.1 Ejecutar pruebas automatizadas y una revisión manual end-to-end del flujo proyecto → catálogo → verificación → adjunto → resumen, y verificar que los criterios de aceptación de las specs se cumplen. Evidencia: pruebas automatizadas ejecutadas (`pytest -q`, 13 passed, 28 warnings) y revisión manual E2E completa reportada por el usuario, incluyendo persistencia.
- [x] 6.2 Revisar que la UI y los artefactos del cambio estén en español y que no existan referencias normativas u obligaciones legales inventadas, y verificarlo con búsqueda en código/contenido antes de entregar.

## Seguimiento de flujo

- Presentar los artefactos OpenSpec para revisión antes de iniciar implementación.
- Iniciar el flujo de implementación/aplicación solo cuando el usuario lo solicite explícitamente tras revisar la propuesta.
