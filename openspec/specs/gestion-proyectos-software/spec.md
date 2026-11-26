# gestion-proyectos-software Specification

## Purpose

Permite registrar y consultar proyectos de software para asociar y dar seguimiento a su verificación de documentación legal.

## Requirements

### Requirement: Registro de proyecto de software
El sistema SHALL permitir crear un proyecto de software con un nombre obligatorio y metadatos descriptivos básicos para identificarlo en la verificación documental.

#### Scenario: Creación exitosa de proyecto
- **WHEN** el usuario crea un proyecto con nombre válido y datos descriptivos opcionales
- **THEN** el sistema guarda el proyecto en SQLite y lo muestra en la lista de proyectos

#### Scenario: Nombre de proyecto faltante
- **WHEN** el usuario intenta crear un proyecto sin nombre
- **THEN** el sistema rechaza la creación y muestra un mensaje de validación en español

### Requirement: Consulta de proyectos registrados
El sistema SHALL mostrar la lista de proyectos registrados y permitir seleccionar un proyecto para ver su estado de verificación documental.

#### Scenario: Listado de proyectos existentes
- **WHEN** el usuario accede a la sección de proyectos
- **THEN** el sistema muestra los proyectos registrados con su información identificativa básica

#### Scenario: Sin proyectos registrados
- **WHEN** el usuario accede a la sección de proyectos y no existen registros
- **THEN** el sistema muestra un estado vacío con una acción clara para registrar el primer proyecto
