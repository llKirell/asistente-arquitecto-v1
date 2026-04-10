from __future__ import annotations

from project_architect.config.constants import DEFAULT_TREE, PROJECT_TYPE_TREES
from project_architect.domain.models import ArchitectureBlueprint, UserIdea
from project_architect.services.ai_architect_service import AIArchitectService
from project_architect.services.alternative_advisor import AlternativeAdvisor
from project_architect.services.context_analyzer import ContextAnalyzer
from project_architect.services.idea_analyzer import IdeaAnalyzer
from project_architect.services.risk_advisor import RiskAdvisor
from project_architect.services.specialist_selector import SpecialistSelector
from project_architect.services.stack_recommender import StackRecommender


class ArchitectureGenerator:
    MODULES = {
        "desktop": ["ui", "services", "domain", "infrastructure", "config", "shared"],
        "web": ["frontend", "backend", "auth", "domain", "services", "infrastructure"],
        "automation": ["orchestrator", "automation clients", "excel exporters", "storage", "logs"],
        "api": ["routes", "schemas", "services", "repositories", "external clients"],
    }

    FIRST_STEPS = {
        "desktop": [
            "Definir entidades principales del negocio.",
            "Crear servicios por proceso operativo.",
            "Conectar la UI solo con servicios, no con Selenium ni Excel directo.",
        ],
        "web": [
            "Separar frontend y backend desde el inicio.",
            "Definir API y modelos antes de construir vistas.",
            "Planificar autenticacion, base de datos y despliegue.",
        ],
        "automation": [
            "Separar reglas del negocio de la automatizacion del navegador.",
            "Crear clientes Selenium por portal o proceso.",
            "Centralizar configuracion, rutas y tiempos de espera.",
        ],
        "api": [
            "Definir contratos de entrada y salida.",
            "Separar validacion, servicios y persistencia.",
            "Diseñar pruebas para casos felices y errores.",
        ],
    }

    def __init__(
        self,
        analyzer: IdeaAnalyzer | None = None,
        context_analyzer: ContextAnalyzer | None = None,
        specialist_selector: SpecialistSelector | None = None,
        stack_recommender: StackRecommender | None = None,
        risk_advisor: RiskAdvisor | None = None,
        alternative_advisor: AlternativeAdvisor | None = None,
        ai_architect_service: AIArchitectService | None = None,
    ) -> None:
        self.analyzer = analyzer or IdeaAnalyzer()
        self.context_analyzer = context_analyzer or ContextAnalyzer()
        self.specialist_selector = specialist_selector or SpecialistSelector()
        self.stack_recommender = stack_recommender or StackRecommender()
        self.risk_advisor = risk_advisor or RiskAdvisor()
        self.alternative_advisor = alternative_advisor or AlternativeAdvisor()
        self.ai_architect_service = ai_architect_service or AIArchitectService()

    def generate(self, idea: UserIdea, ai_mode: str = "auto") -> ArchitectureBlueprint:
        combined = f"{idea.title} {idea.description}"
        project_type, _expert_profile, matches = self.analyzer.analyze(
            combined,
            preferred_target=idea.preferred_target,
        )
        context = self.context_analyzer.analyze(combined, project_type)
        expert_profile = self.specialist_selector.select(context)
        recommendations = self.stack_recommender.recommend(context)
        risks = self.risk_advisor.identify(context)
        alternatives = self.alternative_advisor.suggest(context)
        ai_output = self.ai_architect_service.advise(idea, context, mode=ai_mode)

        summary = self._build_summary(project_type, expert_profile, matches)
        context_summary = self._build_context_summary(context)
        return ArchitectureBlueprint(
            title=idea.title.strip() or "Proyecto sin titulo",
            project_type=project_type,
            expert_profile=expert_profile,
            summary=summary,
            context_summary=context_summary,
            recommended_stack=[item.name for item in recommendations],
            recommendations=recommendations,
            core_modules=self.MODULES[project_type],
            first_steps=self.FIRST_STEPS[project_type],
            key_risks=risks,
            alternatives=alternatives,
            folder_tree=PROJECT_TYPE_TREES.get(project_type, DEFAULT_TREE),
            clarifying_questions=ai_output.clarifying_questions,
            ai_mode=ai_output.mode,
            ai_status=ai_output.status,
            prompt_preview=ai_output.prompt_preview,
        )

    def _build_summary(self, project_type: str, expert_profile: str, matches: list[str]) -> str:
        if matches:
            detected = ", ".join(matches[:6])
            return (
                f"La idea encaja mejor como proyecto de tipo '{project_type}'. "
                f"El perfil experto dominante seria '{expert_profile}'. "
                f"Detecte senales como: {detected}."
            )
        return (
            f"La idea se orienta a un proyecto de tipo '{project_type}' y conviene "
            f"abordarlo con enfoque de '{expert_profile}'."
        )

    @staticmethod
    def _build_context_summary(context) -> str:
        parts = [
            f"alcance {context.user_scope}",
            f"despliegue {context.deployment}",
            f"complejidad {context.complexity}",
        ]
        if context.needs_auth:
            parts.append("requiere autenticacion")
        if context.needs_database:
            parts.append("necesita persistencia")
        if context.needs_integrations:
            parts.append("incluye integraciones")
        if context.needs_automation:
            parts.append("incluye automatizacion")
        if context.needs_ai:
            parts.append("incluye IA")
        return "Contexto detectado: " + ", ".join(parts) + "."
