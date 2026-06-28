from fastapi import HTTPException


def raise_not_found(resource: str):
    raise HTTPException(
        status_code=404,
        detail=f"{resource} not found"
    )