from __future__ import annotations

from project_architect.shared.text import normalize_text


class IdeaAnalyzer:
    KEYWORDS = {
        "desktop": {
            "flet", "tkinter", "escritorio", "local", "excel", "outlook", "windows",
            "operativa", "archivo", "carpeta",
        },
        "web": {
            "pagina web", "web", "sitio", "portal", "multiusuario", "dashboard",
            "cliente", "usuarios", "navegador", "responsive",
        },
        "automation": {
            "selenium", "automatizacion", "scraping", "ocr", "descarga", "reporte",
            "consulta", "correo", "sunat", "portal",
        },
        "api": {
            "api", "endpoint", "integracion", "servicio", "backend", "json", "token",
        },
    }

    EXPERTS = {
        "desktop": "Arquitecto de aplicaciones operativas",
        "web": "Arquitecto full stack",
        "automation": "Especialista en automatizacion y procesos",
        "api": "Arquitecto backend e integraciones",
    }

    def analyze(self, text: str, preferred_target: str = "auto") -> tuple[str, str, list[str]]:
        normalized = normalize_text(text)
        scores = {kind: 0 for kind in self.KEYWORDS}
        matches: list[str] = []

        for kind, keywords in self.KEYWORDS.items():
            for keyword in keywords:
                if keyword in normalized:
                    scores[kind] += 1
                    matches.append(keyword)

        if preferred_target != "auto" and preferred_target in scores:
            scores[preferred_target] += 2

        selected = max(scores, key=scores.get)
        if scores[selected] == 0:
            selected = "desktop" if preferred_target == "auto" else preferred_target

        return selected, self.EXPERTS[selected], sorted(set(matches))
