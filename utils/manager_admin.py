from fastapi import Depends,HTTPException
from utils.auth import get_current_user


def manager_or_admin(
    current_user = Depends(get_current_user)
):

    # 1 = Admin
    # 2 = Manager

    if current_user.role_id not in [1,2]:

        raise HTTPException(
            status_code=403,
            detail="Only Admin or Manager Allowed"
        )

    return current_user