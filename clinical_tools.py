"""
clinical-tools — a tiny MCP server for the MCP workshop showcase.
Demo data only. No real patient information. Not for clinical use.

Run in the MCP Inspector:   mcp dev clinical_tools.py
Run directly (stdio):       python clinical_tools.py
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("clinical-tools")

# ---- mock data (stands in for EHR / Lab / Pharmacy systems) ----
PATIENTS = {
    "P-001": {"name": "A. Sample", "age": 64, "allergies": ["penicillin"], "meds": ["warfarin"]},
    "P-002": {"name": "B. Sample", "age": 41, "allergies": [],            "meds": ["metformin"]},
}
LABS = {
    "P-001": [{"test": "INR", "value": 3.8, "flag": "HIGH"},
              {"test": "HbA1c", "value": 5.4, "flag": "OK"}],
    "P-002": [{"test": "HbA1c", "value": 7.9, "flag": "HIGH"}],
}
INTERACTIONS = {("warfarin", "aspirin"): "increased bleeding risk"}

@mcp.tool()
def lookup_patient(patient_id: str) -> dict:
    """Return a mock patient summary for an ID (try P-001 or P-002). Demo data only."""
    return PATIENTS.get(patient_id, {"error": f"unknown id '{patient_id}' - try P-001 or P-002"})

@mcp.tool()
def latest_labs(patient_id: str) -> list:
    """Return the most recent lab results for a patient. Demo data only."""
    return LABS.get(patient_id, [])

@mcp.tool()
def check_drug(patient_id: str, new_drug: str) -> dict:
    """Check a proposed drug against the patient's current meds and allergies. Demo only."""
    p = PATIENTS.get(patient_id)
    if not p:
        return {"error": f"unknown patient '{patient_id}'"}
    warnings = []
    if new_drug.lower() in [a.lower() for a in p.get("allergies", [])]:
        warnings.append(f"ALLERGY: patient is allergic to {new_drug}")
    for med in p.get("meds", []):
        key = (med.lower(), new_drug.lower())
        if key in INTERACTIONS:
            warnings.append(f"INTERACTION with {med}: {INTERACTIONS[key]}")
    return {"patient": patient_id, "proposed_drug": new_drug,
            "safe": not warnings, "warnings": warnings or ["no conflicts in demo data"]}

@mcp.resource("patients://list")
def all_patients() -> str:
    """The patient roster, as loadable context."""
    return "\n".join(f"{k}: {v['name']} (age {v['age']})" for k, v in PATIENTS.items())

@mcp.prompt()
def triage(patient_id: str) -> str:
    """Reusable triage template - appears as a slash-command in the host."""
    return (f"Pull patient {patient_id}'s record and latest labs, flag any abnormal "
            f"results, and list any medication risks you find.")

if __name__ == "__main__":
    mcp.run()
