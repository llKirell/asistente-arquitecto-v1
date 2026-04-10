from project_architect.domain.models import UserIdea
from project_architect.services.architecture_generator import ArchitectureGenerator


def test_generate_detects_automation_project():
    generator = ArchitectureGenerator()
    blueprint = generator.generate(
        UserIdea(
            title="Consulta SUNAT automatizada",
            description="Necesito selenium, excel, correos y descarga de reportes",
            preferred_target="auto",
        )
    )

    assert blueprint.project_type == "automation"
    assert "Selenium" in blueprint.recommended_stack
