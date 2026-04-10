# Asistente Arquitecto de Proyectos V1

Prototipo inicial de una app que interpreta ideas en lenguaje natural y propone una arquitectura profesional para un nuevo proyecto.

## Objetivo

Permitir que el usuario describa una idea y reciba:

- tipo de proyecto recomendado
- perfil experto dominante
- stack sugerido
- modulos principales
- estructura de carpetas
- primer enfoque tecnico

## Casos de uso de esta V1

- decidir si una idea encaja mejor como app de escritorio o web
- recibir una arquitectura base sin comenzar desde cero
- estandarizar nuevos proyectos con una estructura moderna

## Alcance de la V1

- analisis por reglas y palabras clave
- sugerencia de arquitectura profesional
- interfaz Flet simple para pruebas
- salida lista para convertirse luego en generador automatico de proyectos

## Alcance de la V4

- analiza ideas con contexto y perfil experto
- recomienda stack multi-tecnologia
- sugiere riesgos y alternativas
- genera un proyecto real en disco
- reutiliza la plantilla madre para proyectos Python
- crea esqueletos modernos para web y API
- genera preguntas de aclaracion
- prepara prompts profesionales para IA
- permite integrar un proveedor LLM sin romper el modo local

## Como ejecutar

```powershell
$env:PYTHONPATH="c:\Users\ctrlreckcc\Desktop\ASISTENTE_ARQUITECTO_V1\src"
python -m project_architect.main
```

## Salida generada

Por defecto los proyectos se crean en:

`C:\Users\ctrlreckcc\Desktop\GENERATED_PROJECTS`

## IA en V4

La V4 trae una capa preparada para IA real, pero con fallback local:

- si no hay proveedor configurado, usa analisis local
- si luego conectas un proveedor LLM, la app ya tiene prompts y capa de abstraccion listos
