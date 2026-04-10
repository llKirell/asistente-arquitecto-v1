from __future__ import annotations

from project_architect.domain.models import ClarificationQuestion, ProjectContext, UserIdea


class ClarificationQuestionGenerator:
    def generate(self, idea: UserIdea, context: ProjectContext) -> list[ClarificationQuestion]:
        questions: list[ClarificationQuestion] = []
        description = (idea.description or "").lower()

        if context.user_scope == "interno" and not any(word in description for word in ("usuario", "equipo", "cliente")):
            questions.append(
                ClarificationQuestion(
                    question="Quienes usaran el sistema y cuantos usuarios esperas aproximadamente?",
                    reason="Define si conviene una app local, una web interna o una arquitectura multiusuario.",
                )
            )

        if not context.needs_database:
            questions.append(
                ClarificationQuestion(
                    question="Necesitas guardar historial, reportes o registros para consultas futuras?",
                    reason="Eso cambia la necesidad de base de datos y la estructura del proyecto.",
                )
            )

        if not context.needs_auth and context.project_type in {"web", "api"}:
            questions.append(
                ClarificationQuestion(
                    question="El sistema requerira login, roles o permisos por usuario?",
                    reason="Ayuda a definir autenticacion, seguridad y separacion de responsabilidades.",
                )
            )

        if not context.needs_integrations:
            questions.append(
                ClarificationQuestion(
                    question="Se integrara con Excel, correo, APIs, portales o sistemas externos?",
                    reason="Las integraciones impactan la capa de infraestructura y el diseno tecnico.",
                )
            )

        if not context.needs_ai:
            questions.append(
                ClarificationQuestion(
                    question="Quieres que el proyecto use IA para interpretar texto, sugerir acciones o automatizar decisiones?",
                    reason="Eso habilita proveedores LLM, prompts y nuevos flujos funcionales.",
                )
            )

        return questions[:5]
