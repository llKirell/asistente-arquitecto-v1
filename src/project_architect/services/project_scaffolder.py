from __future__ import annotations

import shutil
from pathlib import Path

from project_architect.config.constants import DEFAULT_OUTPUT_ROOT, MOTHER_TEMPLATE_ROOT
from project_architect.domain.models import ArchitectureBlueprint, GeneratedProject
from project_architect.shared.slug import to_package_name, to_slug


class ProjectScaffolder:
    def __init__(
        self,
        output_root: Path | None = None,
        mother_template_root: Path | None = None,
    ) -> None:
        self.output_root = Path(output_root or DEFAULT_OUTPUT_ROOT)
        self.mother_template_root = Path(mother_template_root or MOTHER_TEMPLATE_ROOT)

    def scaffold(self, blueprint: ArchitectureBlueprint, project_name: str) -> GeneratedProject:
        safe_name = to_slug(project_name or blueprint.title)
        package_name = to_package_name(project_name or blueprint.title)
        project_dir = self.output_root / safe_name

        if project_dir.exists():
            raise FileExistsError(f"Ya existe una carpeta para este proyecto: {project_dir}")

        self.output_root.mkdir(parents=True, exist_ok=True)

        if blueprint.project_type in {"desktop", "automation"}:
            self._build_from_mother_template(project_dir, safe_name, package_name, blueprint)
            main_entry = project_dir / "src" / package_name / "main.py"
        elif blueprint.project_type == "web":
            self._build_web_project(project_dir, safe_name, package_name, blueprint)
            main_entry = project_dir / "README.md"
        else:
            self._build_api_project(project_dir, safe_name, package_name, blueprint)
            main_entry = project_dir / "src" / package_name / "api" / "routes" / "__init__.py"

        notes = [
            f"Proyecto generado en {project_dir}",
            f"Tipo de proyecto: {blueprint.project_type}",
            f"Stack sugerido: {', '.join(blueprint.recommended_stack)}",
        ]
        return GeneratedProject(
            project_name=safe_name,
            output_dir=project_dir,
            main_entry=main_entry,
            notes=notes,
        )

    def _build_from_mother_template(
        self,
        project_dir: Path,
        safe_name: str,
        package_name: str,
        blueprint: ArchitectureBlueprint,
    ) -> None:
        shutil.copytree(
            self.mother_template_root,
            project_dir,
            ignore=shutil.ignore_patterns(
                "__pycache__",
                "*.pyc",
                "*.pyo",
                "app.log",
                "sample_result.json",
            ),
        )

        src_dir = project_dir / "src"
        template_dir = src_dir / "app_template"
        package_dir = src_dir / package_name
        template_dir.rename(package_dir)

        self._replace_in_tree(project_dir, "app_template", package_name)
        self._replace_in_tree(project_dir, "app-template", safe_name)
        self._replace_in_tree(project_dir, "Mi Proyecto", blueprint.title)
        self._replace_in_tree(project_dir, "Plantilla Madre de Proyectos Python", blueprint.title)

        env_example = project_dir / ".env.example"
        if env_example.exists():
            content = env_example.read_text(encoding="utf-8")
            content = content.replace("APP_NAME=Mi Proyecto", f"APP_NAME={blueprint.title}")
            env_example.write_text(content, encoding="utf-8")

        readme_path = project_dir / "README.md"
        readme_content = self._build_readme(safe_name, blueprint)
        readme_path.write_text(readme_content, encoding="utf-8")

    def _build_web_project(
        self,
        project_dir: Path,
        safe_name: str,
        package_name: str,
        blueprint: ArchitectureBlueprint,
    ) -> None:
        frontend_dir = project_dir / "frontend" / "src"
        backend_dir = project_dir / "backend" / "app"
        for path in (
            frontend_dir / "pages",
            frontend_dir / "components",
            frontend_dir / "services",
            backend_dir / "config",
            backend_dir / "domain",
            backend_dir / "services",
            backend_dir / "infrastructure",
            project_dir / "tests",
            project_dir / "docs",
        ):
            path.mkdir(parents=True, exist_ok=True)

        (project_dir / "README.md").write_text(self._build_readme(safe_name, blueprint), encoding="utf-8")
        (project_dir / "frontend" / "package.json").write_text(
            self._frontend_package_json(safe_name),
            encoding="utf-8",
        )
        (project_dir / "frontend" / "src" / "pages" / "index.tsx").write_text(
            self._frontend_index_tsx(blueprint.title),
            encoding="utf-8",
        )
        (project_dir / "backend" / "requirements.txt").write_text(
            "fastapi\nuvicorn\npydantic\n",
            encoding="utf-8",
        )
        (project_dir / "backend" / "app" / "__init__.py").write_text("", encoding="utf-8")
        (project_dir / "backend" / "app" / "main.py").write_text(
            self._backend_fastapi_app(blueprint.title),
            encoding="utf-8",
        )
        (project_dir / "backend" / "app" / "services" / f"{package_name}_service.py").write_text(
            "class ProjectService:\n    pass\n",
            encoding="utf-8",
        )

    def _build_api_project(
        self,
        project_dir: Path,
        safe_name: str,
        package_name: str,
        blueprint: ArchitectureBlueprint,
    ) -> None:
        api_root = project_dir / "src" / package_name
        for path in (
            api_root / "config",
            api_root / "domain",
            api_root / "services",
            api_root / "infrastructure" / "repositories",
            api_root / "infrastructure" / "external_clients",
            api_root / "api" / "routes",
            api_root / "api" / "schemas",
            project_dir / "tests",
            project_dir / "docs",
        ):
            path.mkdir(parents=True, exist_ok=True)

        for init_path in api_root.rglob("*"):
            if init_path.is_dir():
                (init_path / "__init__.py").write_text("", encoding="utf-8")

        (project_dir / "README.md").write_text(self._build_readme(safe_name, blueprint), encoding="utf-8")
        (project_dir / "pyproject.toml").write_text(self._api_pyproject(safe_name), encoding="utf-8")
        (api_root / "main.py").write_text(self._backend_fastapi_app(blueprint.title), encoding="utf-8")
        (api_root / "api" / "routes" / "health.py").write_text(
            "from fastapi import APIRouter\n\nrouter = APIRouter()\n\n@router.get('/health')\ndef health():\n    return {'status': 'ok'}\n",
            encoding="utf-8",
        )

    def _replace_in_tree(self, root: Path, old: str, new: str) -> None:
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            if path.suffix in {".pyc", ".pyo"}:
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if old in content:
                path.write_text(content.replace(old, new), encoding="utf-8")

    def _build_readme(self, safe_name: str, blueprint: ArchitectureBlueprint) -> str:
        return (
            f"# {blueprint.title}\n\n"
            f"Proyecto generado por Asistente Arquitecto V3.\n\n"
            f"## Tipo\n\n{blueprint.project_type}\n\n"
            f"## Perfil experto\n\n{blueprint.expert_profile}\n\n"
            f"## Contexto\n\n{blueprint.context_summary}\n\n"
            f"## Stack sugerido\n\n- " + "\n- ".join(blueprint.recommended_stack) + "\n\n"
            f"## Modulos principales\n\n- " + "\n- ".join(blueprint.core_modules) + "\n\n"
            f"## Primeros pasos\n\n- " + "\n- ".join(blueprint.first_steps) + "\n\n"
            f"## Riesgos principales\n\n- " + "\n- ".join(blueprint.key_risks or ['Sin riesgos detectados']) + "\n"
        )

    @staticmethod
    def _frontend_package_json(safe_name: str) -> str:
        return (
            "{\n"
            f'  "name": "{safe_name}-frontend",\n'
            '  "private": true,\n'
            '  "scripts": {\n'
            '    "dev": "next dev",\n'
            '    "build": "next build"\n'
            "  }\n"
            "}\n"
        )

    @staticmethod
    def _frontend_index_tsx(title: str) -> str:
        return (
            "export default function Home() {\n"
            "  return (\n"
            "    <main style={{ padding: 32, fontFamily: 'Segoe UI, sans-serif' }}>\n"
            f"      <h1>{title}</h1>\n"
            "      <p>Proyecto generado por Asistente Arquitecto V3.</p>\n"
            "    </main>\n"
            "  );\n"
            "}\n"
        )

    @staticmethod
    def _backend_fastapi_app(title: str) -> str:
        return (
            "from fastapi import FastAPI\n\n"
            f"app = FastAPI(title={title!r})\n\n"
            "@app.get('/health')\n"
            "def health():\n"
            "    return {'status': 'ok'}\n"
        )

    @staticmethod
    def _api_pyproject(safe_name: str) -> str:
        return (
            "[project]\n"
            f'name = "{safe_name}"\n'
            'version = "0.1.0"\n'
            'requires-python = ">=3.11"\n'
            'dependencies = ["fastapi", "uvicorn", "pydantic"]\n\n'
            "[build-system]\n"
            'requires = ["setuptools>=68", "wheel"]\n'
            'build-backend = "setuptools.build_meta"\n\n'
            "[tool.setuptools]\n"
            'package-dir = {"" = "src"}\n'
        )
