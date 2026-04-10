from __future__ import annotations

from pathlib import Path

import flet as ft

from project_architect.config.constants import APP_TITLE, DEFAULT_OUTPUT_ROOT
from project_architect.domain.models import UserIdea
from project_architect.services.architecture_generator import ArchitectureGenerator
from project_architect.services.project_scaffolder import ProjectScaffolder


def main(page: ft.Page) -> None:
    generator = ArchitectureGenerator()
    scaffolder = ProjectScaffolder()

    page.title = APP_TITLE
    page.padding = 24
    page.window_width = 1200
    page.window_height = 860
    page.scroll = ft.ScrollMode.AUTO
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#F4F7FB"

    title_input = ft.TextField(
        label="Nombre o titulo de la idea",
        hint_text="Ejemplo: App para consultar SUNAT y exportar reportes",
        border_radius=12,
    )
    description_input = ft.TextField(
        label="Describe tu idea",
        hint_text="Explica que necesitas, quienes la usaran, si es web, escritorio, excel, selenium, correos, etc.",
        multiline=True,
        min_lines=8,
        max_lines=12,
        border_radius=12,
    )
    target_input = ft.Dropdown(
        label="Objetivo preferido",
        value="auto",
        options=[
            ft.dropdown.Option("auto", "Auto detectar"),
            ft.dropdown.Option("desktop", "Aplicacion de escritorio"),
            ft.dropdown.Option("web", "Pagina web"),
            ft.dropdown.Option("automation", "Automatizacion"),
            ft.dropdown.Option("api", "API o backend"),
        ],
        border_radius=12,
    )
    ai_mode_input = ft.Dropdown(
        label="Modo IA",
        value="auto",
        options=[
            ft.dropdown.Option("auto", "Auto"),
            ft.dropdown.Option("local", "Solo local"),
            ft.dropdown.Option("llm", "Intentar proveedor LLM"),
        ],
        border_radius=12,
    )
    project_name_input = ft.TextField(
        label="Nombre de carpeta del proyecto",
        hint_text="Ejemplo: plataforma_clientes_v1",
        border_radius=12,
    )
    output_dir_input = ft.TextField(
        label="Carpeta de salida",
        value=DEFAULT_OUTPUT_ROOT,
        border_radius=12,
    )

    result_summary = ft.Text("Escribe una idea y genera una propuesta profesional.", size=14)
    result_context = ft.Text(size=14, color="#334155")
    result_type = ft.Text(size=16, weight=ft.FontWeight.BOLD, color="#0F172A")
    result_expert = ft.Text(size=15, color="#1D4ED8")
    result_stack = ft.Text(selectable=True)
    result_recommendations = ft.Text(selectable=True)
    result_modules = ft.Text(selectable=True)
    result_steps = ft.Text(selectable=True)
    result_risks = ft.Text(selectable=True)
    result_alternatives = ft.Text(selectable=True)
    result_ai_status = ft.Text(selectable=True, color="#7C3AED")
    result_questions = ft.Text(selectable=True)
    result_prompt = ft.TextField(
        label="Prompt profesional generado",
        multiline=True,
        min_lines=6,
        max_lines=10,
        read_only=True,
        border_radius=12,
    )
    generation_status = ft.Text(color="#0F766E", selectable=True)
    result_tree = ft.TextField(
        label="Estructura recomendada",
        multiline=True,
        min_lines=10,
        max_lines=18,
        read_only=True,
        border_radius=12,
        text_style=ft.TextStyle(font_family="Consolas"),
    )

    def generate_blueprint(_e: ft.ControlEvent) -> None:
        idea = UserIdea(
            title=title_input.value or "",
            description=description_input.value or "",
            preferred_target=target_input.value or "auto",
        )
        blueprint = generator.generate(idea, ai_mode=ai_mode_input.value or "auto")

        result_type.value = f"Tipo recomendado: {blueprint.project_type}"
        result_expert.value = f"Perfil experto: {blueprint.expert_profile}"
        result_summary.value = blueprint.summary
        result_context.value = blueprint.context_summary
        result_stack.value = "Stack sugerido: " + ", ".join(blueprint.recommended_stack)
        result_recommendations.value = "Decisiones tecnicas:\n- " + "\n- ".join(
            f"{item.name} ({item.category}): {item.reason}" for item in blueprint.recommendations
        )
        result_modules.value = "Modulos principales: " + ", ".join(blueprint.core_modules)
        result_steps.value = "Primeros pasos:\n- " + "\n- ".join(blueprint.first_steps)
        result_risks.value = "Riesgos de arquitectura:\n- " + "\n- ".join(
            blueprint.key_risks or ["No se detectaron riesgos criticos con la informacion actual."]
        )
        result_alternatives.value = "Alternativas o caminos posibles:\n- " + "\n- ".join(
            blueprint.alternatives or ["No hay alternativas destacadas con la informacion actual."]
        )
        result_ai_status.value = f"Estado IA: {blueprint.ai_status} | modo efectivo: {blueprint.ai_mode}"
        result_questions.value = "Preguntas de aclaracion:\n- " + "\n- ".join(
            f"{item.question} ({item.reason})" for item in blueprint.clarifying_questions
        )
        result_prompt.value = blueprint.prompt_preview
        result_tree.value = blueprint.folder_tree
        page.update()

    def create_project(_e: ft.ControlEvent) -> None:
        idea = UserIdea(
            title=title_input.value or "",
            description=description_input.value or "",
            preferred_target=target_input.value or "auto",
        )
        blueprint = generator.generate(idea, ai_mode=ai_mode_input.value or "auto")
        try:
            output_root = Path(output_dir_input.value or DEFAULT_OUTPUT_ROOT)
            project_scaffolder = ProjectScaffolder(output_root=output_root)
            generated = project_scaffolder.scaffold(
                blueprint=blueprint,
                project_name=project_name_input.value or idea.title or "nuevo_proyecto",
            )
            generation_status.value = (
                f"Proyecto creado en: {generated.output_dir} | Entrada principal: {generated.main_entry}"
            )
            generation_status.color = "#15803D"
        except Exception as error:
            generation_status.value = f"No se pudo generar el proyecto: {error}"
            generation_status.color = "#B91C1C"
        page.update()

    hero = ft.Container(
        padding=24,
        border_radius=24,
        bgcolor="#0F172A",
        content=ft.Column(
            [
                ft.Text(APP_TITLE, size=30, weight=ft.FontWeight.BOLD, color="#F8FAFC"),
                ft.Text(
                    "Interpreta ideas y las convierte en arquitectura profesional para apps y webs.",
                    size=15,
                    color="#CBD5E1",
                ),
            ],
            spacing=8,
        ),
    )

    form_card = ft.Container(
        padding=20,
        border_radius=20,
        bgcolor="#FFFFFF",
        content=ft.Column(
            [
                ft.Text("Idea del proyecto", size=22, weight=ft.FontWeight.BOLD),
                title_input,
                description_input,
                target_input,
                ai_mode_input,
                project_name_input,
                output_dir_input,
                ft.ElevatedButton(
                    "Generar propuesta V4",
                    on_click=generate_blueprint,
                    bgcolor="#1D4ED8",
                    color="#FFFFFF",
                    height=46,
                ),
                ft.OutlinedButton(
                    "Crear proyecto V3",
                    on_click=create_project,
                    height=46,
                ),
                generation_status,
            ],
            spacing=16,
        ),
    )

    result_card = ft.Container(
        padding=20,
        border_radius=20,
        bgcolor="#FFFFFF",
        content=ft.Column(
            [
                ft.Text("Resultado arquitectonico", size=22, weight=ft.FontWeight.BOLD),
                result_type,
                result_expert,
                result_summary,
                result_context,
                ft.Divider(),
                result_stack,
                result_recommendations,
                result_modules,
                result_steps,
                result_risks,
                result_alternatives,
                result_ai_status,
                result_questions,
                result_prompt,
                result_tree,
            ],
            spacing=12,
        ),
    )

    page.add(
        ft.Column(
            [
                hero,
                ft.ResponsiveRow(
                    [
                        ft.Column(col={"sm": 12, "lg": 6}, controls=[form_card]),
                        ft.Column(col={"sm": 12, "lg": 6}, controls=[result_card]),
                    ],
                    spacing=16,
                ),
            ],
            spacing=20,
        )
    )
