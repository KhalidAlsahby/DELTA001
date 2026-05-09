from fastapi import Header, HTTPException


ROLE_PERMISSIONS = {
    "service_manager": {"*"},
    "workshop_supervisor": {"work_orders.read", "work_orders.write"},
    "technician": {"work_orders.read"},
    "parts_specialist": {"work_orders.read", "parts.write"},
}


def authorize(required_permission: str, x_role: str = Header(default="technician")) -> str:
    permissions = ROLE_PERMISSIONS.get(x_role, set())
    if "*" in permissions or required_permission in permissions:
        return x_role
    raise HTTPException(status_code=403, detail="Forbidden")
