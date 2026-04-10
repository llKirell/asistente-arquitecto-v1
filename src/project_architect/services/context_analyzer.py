from __future__ import annotations

from project_architect.domain.models import ProjectContext
from project_architect.shared.text import normalize_text


class ContextAnalyzer:
    def analyze(self, text: str, project_type: str) -> ProjectContext:
        normalized = normalize_text(text)
        signals: list[str] = []

        multiuser_terms = ("multiusuario", "usuarios", "clientes", "roles", "equipo")
        auth_terms = ("login", "autenticacion", "usuarios", "roles", "permisos", "sesion")
        db_terms = ("base de datos", "crud", "registros", "clientes", "historial", "dashboard")
        integration_terms = ("api", "correo", "outlook", "excel", "sunat", "sap", "erp", "webhook")
        automation_terms = ("selenium", "playwright", "automatizacion", "scraping", "ocr", "descarga")
        ai_terms = ("ia", "inteligencia artificial", "openai", "interpretar", "chat", "asistente")

        user_scope = "multiusuario" if self._contains_any(normalized, multiuser_terms) else "interno"
        deployment = "web" if project_type in {"web", "api"} else "local"
        complexity = "alta" if self._contains_any(normalized, ("workflow", "integracion", "dashboard", "roles", "api")) else "media"

        needs_auth = self._contains_any(normalized, auth_terms)
        needs_database = self._contains_any(normalized, db_terms) or project_type in {"web", "api"}
        needs_integrations = self._contains_any(normalized, integration_terms)
        needs_automation = self._contains_any(normalized, automation_terms) or project_type == "automation"
        needs_ai = self._contains_any(normalized, ai_terms)

        for term_group in (multiuser_terms, auth_terms, db_terms, integration_terms, automation_terms, ai_terms):
            for term in term_group:
                if term in normalized:
                    signals.append(term)

        return ProjectContext(
            project_type=project_type,
            user_scope=user_scope,
            deployment=deployment,
            complexity=complexity,
            needs_auth=needs_auth,
            needs_database=needs_database,
            needs_integrations=needs_integrations,
            needs_automation=needs_automation,
            needs_ai=needs_ai,
            signals=sorted(set(signals)),
        )

    @staticmethod
    def _contains_any(text: str, terms: tuple[str, ...]) -> bool:
        return any(term in text for term in terms)
