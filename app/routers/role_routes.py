from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Role, UserRole, User
from app.schemas import (
    RoleCreate,
    AssignRole
)

router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


@router.post("/create")
def create_role(
    data: RoleCreate,
    db: Session = Depends(get_db)
):

    existing = db.query(Role).filter(
        Role.role_name == data.role_name
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Role already exists"
        )

    role = Role(
        role_name=data.role_name
    )

    db.add(role)
    db.commit()
    db.refresh(role)

    return {
        "message": "Role Created",
        "role": role.role_name
    }




@router.post("/assign-role")
def assign_role(
    data: AssignRole,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.id == data.user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    role = db.query(Role).filter(
        Role.id == data.role_id
    ).first()

    if not role:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    user_role = UserRole(
        user_id=data.user_id,
        role_id=data.role_id
    )

    db.add(user_role)
    db.commit()

    return {
        "message": "Role Assigned Successfully"
    }




@router.get("/users/{id}/roles")
def get_user_roles(
    id: int,
    db: Session = Depends(get_db)
):

    user_role = db.query(UserRole).filter(
        UserRole.user_id == id
    ).first()

    if not user_role:
        raise HTTPException(
            status_code=404,
            detail="No role assigned"
        )

    role = db.query(Role).filter(
        Role.id == user_role.role_id
    ).first()

    return {
        "user_id": id,
        "role": role.role_name
    }




@router.get("/users/{id}/permissions")
def get_permissions(
    id: int,
    db: Session = Depends(get_db)
):

    user_role = db.query(UserRole).filter(
        UserRole.user_id == id
    ).first()

    if not user_role:
        raise HTTPException(
            status_code=404,
            detail="No role assigned"
        )

    role = db.query(Role).filter(
        Role.id == user_role.role_id
    ).first()

    permissions = {
        "Admin": [
            "Full Access"
        ],

        "Analyst": [
            "Upload Documents",
            "Edit Documents"
        ],

        "Auditor": [
            "Review Documents"
        ],

        "Client": [
            "View Company Documents"
        ]
    }

    return {
        "role": role.role_name,
        "permissions": permissions.get(
            role.role_name,
            []
        )
    }