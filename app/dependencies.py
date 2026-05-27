from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, UserRole, Role
from app.auth import SECRET_KEY, ALGORITHM

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)



def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    credentials_exception = HTTPException(
        status_code=401,
        detail="Invalid Token"
    )

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")

        if email is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(
        User.email == email
    ).first()

    if user is None:
        raise credentials_exception

    return user




def role_required(required_role: str):

    def checker(
        current_user=Depends(get_current_user),
        db: Session = Depends(get_db)
    ):

        user_role = (
            db.query(UserRole)
            .filter(UserRole.user_id == current_user.id)
            .first()
        )

        if not user_role:
            raise HTTPException(
                status_code=403,
                detail="No role assigned"
            )

        role = db.query(Role).filter(
            Role.id == user_role.role_id
        ).first()

        if role.role_name != required_role:

            raise HTTPException(
                status_code=403,
                detail="Permission Denied"
            )

        return current_user

    return checker