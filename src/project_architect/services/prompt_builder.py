from __future__ import annotations

from project_architect.domain.models import ProjectContext, UserIdea


class PromptBuilder:
    def build_architect_prompt(self, idea: UserIdea, context: ProjectContext) -> str:
        return (
            "Actua como un arquitecto senior de software. "
            "Analiza la idea del usuario de manera profesional, detecta el tipo de proyecto, "
            "recomienda stack, riesgos, modulos y primeros pasos. "
            f"Idea: {idea.title}. "
            f"Descripcion: {idea.description}. "
            f"Contexto detectado: tipo={context.project_type}, alcance={context.user_scope}, "
            f"despliegue={context.deployment}, complejidad={context.complexity}, "
            f"auth={context.needs_auth}, db={context.needs_database}, "
            f"integraciones={context.needs_integrations}, automatizacion={context.needs_automation}, "
            f"ia={context.needs_ai}. "
            "Responde con recomendaciones concretas y razonadas."
        )
