"""Deterministic architecture registry for the planned GII workforce.

These records describe roles and assignment slots. They do not launch separate
LLM processes. Runtime execution is handled by scheduled jobs and services.
"""
from .config import DEPARTMENTS, BRANCH_COUNTS, PLANNED_AGENT_SLOTS

def build_registry():
    branches = []
    branch_no = 1
    for department, count in zip(DEPARTMENTS, BRANCH_COUNTS):
        for local_no in range(1, count + 1):
            branches.append({
                "branch_id": f"GII-B{branch_no:03d}",
                "department": department,
                "name": f"{department} / Branch {local_no:02d}",
            })
            branch_no += 1
    # Allocate exactly 1,844 planning slots across 308 branches:
    # 152 branches receive 6 slots, and 156 receive 5 slots.
    agent_no = 1
    for index, branch in enumerate(branches):
        slot_count = 6 if index < 152 else 5
        branch["agents"] = []
        for slot in range(slot_count):
            branch["agents"].append({
                "agent_id": f"GII-A{agent_no:04d}",
                "role": "researcher" if slot < slot_count - 2 else (
                    "branch_auditor" if slot == slot_count - 2 else "branch_lead"
                ),
                "status": "planned",
            })
            agent_no += 1
    assert len(branches) == 308
    assert agent_no - 1 == PLANNED_AGENT_SLOTS
    return branches

BRANCH_REGISTRY = build_registry()
