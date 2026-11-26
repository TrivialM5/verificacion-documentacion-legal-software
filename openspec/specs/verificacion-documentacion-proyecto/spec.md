# verificacion-documentacion-proyecto Specification

## Purpose

Permite verificar por proyecto el estado de la documentación legal, visualizar progreso, identificar pendientes y gestionar adjuntos opcionales sin asumir cumplimiento legal.

## Requirements

### Requirement: Estado documental por proyecto
El sistema SHALL permitir marcar cada tipo de documento del catálogo para un proyecto como `disponible`, `pendiente` o `no aplicable`.

#### Scenario: Cambio de estado documental
- **WHEN** el usuario selecciona un estado válido para un documento del proyecto
- **THEN** el sistema guarda el estado en SQLite y actualiza la lista de verificación del proyecto

#### Scenario: Estado inválido
- **WHEN** el sistema recibe un estado distinto de `disponible`, `pendiente` o `no aplicable`
- **THEN** el sistema rechaza el cambio y mantiene el estado anterior

### Requirement: Porcentaje de completitud documental
El sistema SHALL calcular y mostrar el porcentaje de documentación completada por proyecto usando reglas verificables sobre los estados del catálogo.

#### Scenario: Cálculo con documentos aplicables
- **WHEN** un proyecto tiene documentos en distintos estados
- **THEN** el sistema muestra un porcentaje basado en documentos `disponible` frente a documentos aplicables, excluyendo los `no aplicable`

#### Scenario: Proyecto sin documentos aplicables
- **WHEN** todos los documentos del proyecto están marcados como `no aplicable` o no hay documentos aplicables configurados
- **THEN** el sistema muestra un estado de completitud definido y evita divisiones por cero

### Requirement: Resumen de documentos pendientes
El sistema SHALL generar un resumen visible de los documentos pendientes de un proyecto.

#### Scenario: Proyecto con pendientes
- **WHEN** un proyecto tiene uno o más documentos en estado `pendiente`
- **THEN** el sistema muestra un resumen con los documentos pendientes y su información básica

#### Scenario: Proyecto sin pendientes
- **WHEN** un proyecto no tiene documentos en estado `pendiente`
- **THEN** el sistema muestra un resumen indicando que no hay pendientes

### Requirement: Adjuntos PDF opcionales con metadatos locales
El sistema SHALL permitir adjuntar opcionalmente un archivo PDF por documento de proyecto, almacenando el archivo localmente y sus metadatos en SQLite.

#### Scenario: Adjuntar PDF válido
- **WHEN** el usuario adjunta un archivo PDF a un documento del proyecto
- **THEN** el sistema guarda el archivo en almacenamiento local, registra metadatos en SQLite y muestra el adjunto asociado

#### Scenario: Archivo no permitido
- **WHEN** el usuario intenta adjuntar un archivo que no es PDF
- **THEN** el sistema rechaza el adjunto y muestra un mensaje de validación

### Requirement: Adjuntos no implican cumplimiento legal
El sistema SHALL presentar los adjuntos como evidencia documental opcional y SHALL indicar que un archivo adjunto no constituye prueba automática de cumplimiento legal.

#### Scenario: Visualización de documento con adjunto
- **WHEN** el usuario visualiza un documento con PDF adjunto
- **THEN** la interfaz muestra el adjunto y un aviso visible de que no implica cumplimiento legal automático
