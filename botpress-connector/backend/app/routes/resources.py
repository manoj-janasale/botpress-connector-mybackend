import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Resource
from app.schemas import ResourceCreate, ResourceResponse

router = APIRouter(
    prefix="/api/v1/resources",
    tags=["resources"],
)


@router.post(
    "",
    response_model=ResourceResponse,
)
def create_resource(
    payload: ResourceCreate,
    db: Session = Depends(get_db),
):
    resource = Resource(
        id=str(uuid.uuid4()),
        account_name=payload.account_name,
        resource_name=payload.resource_name,
        webhook_id=payload.webhook_id,
        encryption_key=payload.encryption_key,
        user_id=payload.user_id,
        description=payload.description,
        validated=False,
    )

    db.add(resource)
    db.commit()
    db.refresh(resource)

    return resource


@router.get(
    "",
    response_model=list[ResourceResponse],
)
def list_resources(
    db: Session = Depends(get_db),
):
    return db.query(Resource).order_by(
        Resource.created_at.desc()
    ).all()