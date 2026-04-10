from __future__ import annotations

from project_architect.domain.models import ProjectContext


class SpecialistSelector:
    def select(self, context: ProjectContext) -> str:
        if context.needs_ai:
            return "Arquitecto de soluciones con IA"
        if context.project_type == "web" and context.user_scope == "multiusuario":
            return "Arquitecto full stack para productos web"
        if context.project_type == "api":
            return "Arquitecto backend e integraciones"
        if context.needs_automation:
            return "Especialista en automatizacion y procesos"
        return "Arquitecto de aplicaciones operativas"
