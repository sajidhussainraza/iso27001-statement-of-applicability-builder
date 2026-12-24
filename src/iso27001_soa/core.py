"""Statement of Applicability checks for ISO/IEC 27001:2022 Clause 6.1.3."""
THEMES = {"5": "Organisational", "6": "People", "7": "Physical", "8": "Technological"}

def theme_of(control_id):
    parts = str(control_id).replace("A.", "").split(".")
    return THEMES.get(parts[0], "Unknown") if parts else "Unknown"

def analyze(data):
    controls = data.get("controls", []) if isinstance(data, dict) else data
    applicable = [c for c in controls if c.get("applicable")]
    excluded = [c for c in controls if not c.get("applicable")]
    implemented = [c for c in applicable if c.get("status") == "implemented"]
    partial = [c for c in applicable if c.get("status") == "partial"]
    gaps = [c["id"] for c in applicable if c.get("status") != "implemented"]
    unjustified = [c["id"] for c in excluded if not str(c.get("justification", "")).strip()]
    missing_just = [c["id"] for c in applicable if not str(c.get("justification", "")).strip()]
    themes = {}
    for c in controls:
        t = theme_of(c.get("id", ""))
        themes[t] = themes.get(t, 0) + 1
    coverage = round(100 * (len(implemented) + 0.5 * len(partial)) / len(applicable), 1) if applicable else 0
    return {
        "total_controls": len(controls),
        "applicable": len(applicable), "excluded": len(excluded),
        "implemented": len(implemented), "partial": len(partial),
        "coverage_percent": coverage,
        "implementation_gaps": gaps,
        "unjustified_exclusions": unjustified,
        "applicable_without_justification": missing_just,
        "controls_by_theme": themes,
        "soa_ready": not unjustified and not missing_just,
    }
