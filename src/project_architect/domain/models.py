from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class UserIdea:
    title: str
    description: str
    preferred_target: str = "auto"


@dataclass(slots=True)
class ProjectContext:
    project_type: str
    user_scope: str
    deployment: str
    complexity: str
    needs_auth: bool
    needs_database: bool
    needs_integrations: bool
    needs_automation: bool
    needs_ai: bool
    signals: list[str] = field(default_factory=list)


@dataclass(slots=True)
class TechnologyRecommendation:
    name: str
    category: str
    reason: str


@dataclass(slots=True)
class ClarificationQuestion:
    question: str
    reason: str


@dataclass(slots=True)
class AIAdvisorOutput:
    mode: str
    status: str
    prompt_preview: str
    clarifying_questions: list[ClarificationQuestion] = field(default_factory=list)
    ai_notes: list[str] = field(default_factory=list)


@dataclass(slots=True)
class ArchitectureBlueprint:
    title: str
    project_type: str
    expert_profile: str
    summary: str
    context_summary: str = ""
    recommended_stack: list[str] = field(default_factory=list)
    recommendations: list[TechnologyRecommendation] = field(default_factory=list)
    core_modules: list[str] = field(default_factory=list)
    first_steps: list[str] = field(default_factory=list)
    key_risks: list[str] = field(default_factory=list)
    alternatives: list[str] = field(default_factory=list)
    folder_tree: str = ""
    clarifying_questions: list[ClarificationQuestion] = field(default_factory=list)
    ai_mode: str = "local"
    ai_status: str = ""
    prompt_preview: str = ""


@dataclass(slots=True)
class GeneratedProject:
    project_name: str
    output_dir: Path
    main_entry: Path
    notes: list[str] = field(default_factory=list)
