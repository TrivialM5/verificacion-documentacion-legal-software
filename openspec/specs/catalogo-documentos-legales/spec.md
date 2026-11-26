# catalogo-documentos-legales Specification

## Purpose

Permite administrar un catálogo configurable de tipos de documentos legales para proyectos de software, sin inventar obligaciones ni referencias normativas.

## Requirements

### Requirement: Catálogo configurable de documentos legales
El sistema SHALL permitir administrar tipos de documentos legales con nombre, descripción, categoría, finalidad y referencia normativa verificada o pendiente.

#### Scenario: Alta de tipo de documento
- **WHEN** el usuario crea un tipo de documento con los campos requeridos del catálogo
- **THEN** el sistema guarda el tipo de documento y lo muestra en el catálogo configurable

#### Scenario: Edición de tipo de documento
- **WHEN** el usuario modifica un tipo de documento existente
- **THEN** el sistema persiste los cambios y muestra la información actualizada

### Requirement: Referencias normativas no inventadas
El sistema SHALL mostrar referencias normativas solo cuando hayan sido registradas como verificadas y SHALL identificar claramente las referencias pendientes o no verificadas.

#### Scenario: Documento con referencia verificada
- **WHEN** un tipo de documento tiene una referencia normativa marcada como verificada
- **THEN** el sistema muestra la referencia junto con la información del documento

#### Scenario: Documento sin referencia verificada
- **WHEN** un tipo de documento no tiene referencia normativa verificada
- **THEN** el sistema muestra un indicador visible de “Referencia pendiente de validación” y no presenta texto normativo inventado

### Requirement: Catálogo inicial sin supuestos legales
El sistema SHALL iniciar el catálogo sin obligaciones legales ni referencias normativas predefinidas inventadas, permitiendo que el usuario configure el contenido.

#### Scenario: Primera ejecución sin catálogo precargado
- **WHEN** el usuario accede al catálogo en una instalación nueva sin datos configurados
- **THEN** el sistema muestra el catálogo vacío o solo estructuras configurables sin contenido legal inventado
