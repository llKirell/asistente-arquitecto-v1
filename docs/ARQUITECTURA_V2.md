# Arquitectura V2

## Objetivo

Evolucionar la V1 desde un clasificador simple hacia un asistente que piense como arquitecto de software.

## Flujo V2

1. `intent_interpreter`
   Interpreta la idea libre del usuario.

2. `context_analyzer`
   Detecta alcance, usuarios, despliegue, autenticacion, datos, integraciones, automatizacion e IA.

3. `specialist_selector`
   Elige el perfil experto dominante segun el contexto.

4. `stack_recommender`
   Recomienda tecnologias aunque no sean Python.

5. `risk_advisor`
   Expone riesgos de arquitectura.

6. `alternative_advisor`
   Sugiere caminos alternativos cuando hay varias opciones razonables.

7. `architecture_generator`
   Ensambla el blueprint final para UI o futura exportacion.

## Meta de la V2

No solo responder "usa Python", sino justificar porque conviene web, desktop, backend, IA o automatizacion.

## Continuidad hacia V3

La V3 toma el blueprint final y lo convierte en un proyecto real sobre disco.

- `project_scaffolder`
  Genera estructura fisica del proyecto.

- `template_adapter`
  Reutiliza la plantilla madre para proyectos Python y ajusta nombres base.

- `stack_specific_builder`
  Crea esqueletos web o API cuando el proyecto no encaja en la plantilla Python base.

## Continuidad hacia V4

La V4 agrega una capa de inteligencia asistida:

- `clarification_question_generator`
  Detecta informacion faltante y formula preguntas concretas.

- `prompt_builder`
  Prepara prompts profesionales para proveedores LLM.

- `llm_provider`
  Desacopla la app de cualquier proveedor concreto.

- `ai_architect_service`
  Combina contexto, preguntas y prompts, y usa fallback local cuando no hay IA disponible.
