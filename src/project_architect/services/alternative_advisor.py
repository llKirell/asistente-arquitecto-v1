from __future__ import annotations

from project_architect.domain.models import ProjectContext


class AlternativeAdvisor:
    def suggest(self, context: ProjectContext) -> list[str]:
        alternatives: list[str] = []
        if context.project_type == "automation":
            alternatives.append("Si el portal es moderno y cambiante, Playwright puede ser mas robusto que Selenium.")
        if context.project_type == "web":
            alternatives.append("Si quieres un stack unificado, tambien podrias evaluar Next.js full stack antes de separar frontend y backend.")
        if context.project_type == "desktop":
            alternatives.append("Si luego habra muchos usuarios remotos, convendria migrar a una web interna.")
        if context.needs_database:
            alternatives.append("Si el sistema empieza simple, SQLite puede servir al inicio, pero PostgreSQL es mejor para crecer.")
        return alternatives
