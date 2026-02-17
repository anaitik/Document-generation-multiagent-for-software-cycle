"""
State manager for project pipeline state.
Orchestrator holds state in-memory; this module can be extended for persistence (Redis/DB).
"""
from typing import Dict, Any


def serialize_state(state: Dict[str, Any]) -> Dict[str, Any]:
    """Serialize orchestrator state for storage or API response."""
    return dict(state)
