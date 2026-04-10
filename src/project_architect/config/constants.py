APP_TITLE = "Asistente Arquitecto de Proyectos V4"
DEFAULT_OUTPUT_ROOT = r"C:\Users\ctrlreckcc\Desktop\GENERATED_PROJECTS"
MOTHER_TEMPLATE_ROOT = r"C:\Users\ctrlreckcc\Desktop\PLANTILLA_MADRE_PROYECTOS"

PROJECT_TYPE_TREES = {
    "desktop": """src/
  proyecto/
    config/
    domain/
    services/
    infrastructure/
      automation/
      excel/
      storage/
    ui/
    shared/
tests/
data/
logs/""",
    "web": """frontend/
  src/
    pages/
    components/
    services/
backend/
  app/
    config/
    domain/
    services/
    infrastructure/
tests/
docs/""",
    "automation": """src/
  proyecto/
    config/
    domain/
    services/
    infrastructure/
      automation/
      excel/
      mail/
      storage/
    shared/
tests/
data/
logs/""",
    "api": """src/
  proyecto/
    config/
    domain/
    services/
    infrastructure/
      repositories/
      external_clients/
    api/
      routes/
      schemas/
tests/
docs/""",
}

DEFAULT_TREE = """src/
  proyecto/
    config/
    domain/
    services/
    infrastructure/
    ui/
tests/
docs/"""
