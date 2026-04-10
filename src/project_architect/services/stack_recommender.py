from __future__ import annotations

from project_architect.domain.models import ProjectContext, TechnologyRecommendation


class StackRecommender:
    def recommend(self, context: ProjectContext) -> list[TechnologyRecommendation]:
        recommendations: list[TechnologyRecommendation] = []

        if context.project_type == "desktop":
            recommendations.extend(
                [
                    TechnologyRecommendation("Python", "lenguaje", "Rapido para procesos internos y automatizacion."),
                    TechnologyRecommendation("Flet", "ui", "Permite construir apps operativas modernas con una sola base Python."),
                    TechnologyRecommendation("Pydantic o dataclasses", "modelado", "Ayudan a validar y estructurar datos."),
                ]
            )

        if context.project_type == "web":
            recommendations.extend(
                [
                    TechnologyRecommendation("Next.js", "frontend", "Ideal para una web moderna con buen DX y escalabilidad."),
                    TechnologyRecommendation("FastAPI", "backend", "Backend rapido para APIs y logica de negocio."),
                    TechnologyRecommendation("PostgreSQL", "database", "Base solida para datos relacionales y reportes."),
                ]
            )

        if context.project_type == "automation":
            recommendations.extend(
                [
                    TechnologyRecommendation("Python", "lenguaje", "Excelente para automatizacion operativa y procesamiento."),
                    TechnologyRecommendation("Playwright o Selenium", "automation", "Dependiendo del portal y compatibilidad requerida."),
                    TechnologyRecommendation("OpenPyXL o Pandas", "excel", "Cubren exportacion, consolidacion y transformacion."),
                ]
            )

        if context.project_type == "api":
            recommendations.extend(
                [
                    TechnologyRecommendation("FastAPI", "backend", "Permite construir APIs limpias y tipadas."),
                    TechnologyRecommendation("Pydantic", "schemas", "Valida contratos de entrada y salida."),
                    TechnologyRecommendation("PostgreSQL", "database", "Buena base para persistencia profesional."),
                ]
            )

        if context.needs_auth:
            recommendations.append(
                TechnologyRecommendation("JWT o sesiones seguras", "auth", "Necesario para controlar acceso y perfiles.")
            )
        if context.needs_integrations:
            recommendations.append(
                TechnologyRecommendation("Adaptadores por integracion", "architecture", "Evita acoplar APIs, correos o Excel al negocio.")
            )
        if context.needs_ai:
            recommendations.append(
                TechnologyRecommendation("OpenAI API", "ai", "Permite interpretar ideas, resumir requerimientos y generar propuestas.")
            )
        if context.complexity == "alta":
            recommendations.append(
                TechnologyRecommendation("Docker", "devops", "Facilita despliegue consistente y entornos repetibles.")
            )

        return recommendations
