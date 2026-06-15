from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.connector.config import TargetConfig
from app.connector.errors import ConnectorError
from app.connector.scanner import BotpressScanner
from app.database import get_db
from app.models import Resource

router = APIRouter(
    prefix="/api/v1/resources",
    tags=["validation"],
)


@router.post("/{resource_id}/validate")
def validate_resource(
    resource_id: str,
    db: Session = Depends(get_db),
):
    resource = (
        db.query(Resource)
        .filter(Resource.id == resource_id)
        .first()
    )

    if not resource:
        raise HTTPException(
            status_code=404,
            detail="Resource not found.",
        )

    scanner = BotpressScanner(
        TargetConfig(
            webhook_id=resource.webhook_id,
            account_name=resource.account_name,
            resource_name=resource.resource_name,
        )
    )

    try:
        result = scanner.validate_target()

        resource.validated = True
        db.commit()

        return result

    except ConnectorError as exc:
        resource.validated = False
        db.commit()

        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )