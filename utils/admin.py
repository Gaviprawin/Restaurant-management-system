from fastapi import Depends,HTTPException
from utils.auth import get_current_user


def admin_only(
    current_user = Depends(get_current_user)
):

    if current_user.role_id != 1:

        raise HTTPException(
            status_code=403,
            detail="Only Admin Allowed"
        )

    return current_user