from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(slots=True)
class LLMResponse:
    content: str
    provider_name: str


class BaseLLMProvider:
    provider_name = "base"

    def is_available(self) -> bool:
        return False

    def generate(self, prompt: str) -> LLMResponse:
        raise NotImplementedError


class MockLLMProvider(BaseLLMProvider):
    provider_name = "mock"

    def is_available(self) -> bool:
        return True

    def generate(self, prompt: str) -> LLMResponse:
        preview = prompt[:220] + ("..." if len(prompt) > 220 else "")
        return LLMResponse(
            content=(
                "Modo mock activo. No hay proveedor LLM real configurado. "
                f"Vista previa del prompt: {preview}"
            ),
            provider_name=self.provider_name,
        )


class OpenAIEnvProvider(BaseLLMProvider):
    provider_name = "openai_env"

    def is_available(self) -> bool:
        return bool(os.getenv("OPENAI_API_KEY"))

    def generate(self, prompt: str) -> LLMResponse:
        return LLMResponse(
            content=(
                "Proveedor OpenAI detectado por entorno. "
                "La integracion real puede conectarse aqui cuando se agregue el cliente HTTP o SDK."
            ),
            provider_name=self.provider_name,
        )
