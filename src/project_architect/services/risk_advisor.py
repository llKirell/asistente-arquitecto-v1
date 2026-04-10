from __future__ import annotations

from project_architect.domain.models import ProjectContext


class RiskAdvisor:
    def identify(self, context: ProjectContext) -> list[str]:
        risks: list[str] = []
        if context.needs_auth:
            risks.append("Si no se define autenticacion desde el inicio, luego costara mucho incorporar permisos y sesiones.")
        if context.needs_database:
            risks.append("Un modelo de datos improvisado puede romper reportes, filtros y trazabilidad.")
        if context.needs_integrations:
            risks.append("Mezclar integraciones externas con la logica principal vuelve fragil el mantenimiento.")
        if context.needs_automation:
            risks.append("Acoplar Selenium o Playwright a la UI complica pruebas y cambios de portal.")
        if context.user_scope == "multiusuario":
            risks.append("Si el sistema crecera a varios usuarios, conviene definir roles, auditoria y concurrencia.")
        if context.needs_ai:
            risks.append("La IA requiere control de costos, prompts versionados y manejo de errores del proveedor.")
        return risks
