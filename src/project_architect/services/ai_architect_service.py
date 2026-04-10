from __future__ import annotations

from project_architect.domain.models import AIAdvisorOutput, ProjectContext, UserIdea
from project_architect.services.clarification_question_generator import ClarificationQuestionGenerator
from project_architect.services.llm_provider import BaseLLMProvider, MockLLMProvider, OpenAIEnvProvider
from project_architect.services.prompt_builder import PromptBuilder


class AIArchitectService:
    def __init__(
        self,
        prompt_builder: PromptBuilder | None = None,
        question_generator: ClarificationQuestionGenerator | None = None,
        provider: BaseLLMProvider | None = None,
    ) -> None:
        self.prompt_builder = prompt_builder or PromptBuilder()
        self.question_generator = question_generator or ClarificationQuestionGenerator()
        self.provider = provider or self._resolve_provider()

    def advise(self, idea: UserIdea, context: ProjectContext, mode: str = "auto") -> AIAdvisorOutput:
        prompt = self.prompt_builder.build_architect_prompt(idea, context)
        questions = self.question_generator.generate(idea, context)

        if mode == "local":
            return AIAdvisorOutput(
                mode="local",
                status="Modo local activo. Analisis por reglas con soporte de preguntas inteligentes.",
                prompt_preview=prompt,
                clarifying_questions=questions,
                ai_notes=["No se llamo a ningun proveedor LLM externo."],
            )

        if self.provider.is_available():
            response = self.provider.generate(prompt)
            return AIAdvisorOutput(
                mode="llm",
                status=f"Proveedor disponible: {response.provider_name}",
                prompt_preview=prompt,
                clarifying_questions=questions,
                ai_notes=[response.content],
            )

        return AIAdvisorOutput(
            mode="fallback",
            status="No hay proveedor LLM configurado. Se uso fallback local.",
            prompt_preview=prompt,
            clarifying_questions=questions,
            ai_notes=["Configura OPENAI_API_KEY para habilitar un proveedor preparado para IA."],
        )

    @staticmethod
    def _resolve_provider() -> BaseLLMProvider:
        provider = OpenAIEnvProvider()
        if provider.is_available():
            return provider
        return MockLLMProvider()
