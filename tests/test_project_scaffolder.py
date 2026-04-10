from pathlib import Path

from project_architect.domain.models import ArchitectureBlueprint
from project_architect.services.project_scaffolder import ProjectScaffolder


def test_scaffolder_creates_api_project(tmp_path):
    scaffolder = ProjectScaffolder(output_root=tmp_path, mother_template_root=tmp_path / "missing")
    blueprint = ArchitectureBlueprint(
        title="API Clientes",
        project_type="api",
        expert_profile="Arquitecto backend e integraciones",
        summary="Demo",
        context_summary="Contexto detectado: despliegue web.",
        recommended_stack=["FastAPI", "PostgreSQL"],
        core_modules=["routes", "services"],
        first_steps=["Definir contratos."],
    )

    generated = scaffolder.scaffold(blueprint, "api_clientes")

    assert generated.output_dir.exists()
    assert (generated.output_dir / "src" / "api_clientes" / "main.py").exists()
