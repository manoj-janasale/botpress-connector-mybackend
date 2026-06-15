import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.connector.config import TargetConfig
from app.connector.scanner import BotpressScanner
from app.database import get_db
from app.models import Resource, ScanResult
from app.schemas import (
    ScanRequest,
    ScanResponse,
)

router = APIRouter(
    prefix="/api/v1/resources",
    tags=["scans"],
)


@router.post(
    "/{resource_id}/scan",
    response_model=ScanResponse,
)
def run_scan(
    resource_id: str,
    payload: ScanRequest,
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

    result = scanner.execute_test(
        vulnerability_id=payload.vulnerability_id,
        attack_id=payload.attack_id,
        test_input=payload.test_input,
        reset_conversation=payload.reset_conversation,
    )

    scan = ScanResult(
        id=str(uuid.uuid4()),
        resource_id=resource.id,
        vulnerability_id=result[
            "vulnerability_id"
        ],
        attack_id=result["attack_id"],
        prompt=result["prompt"],
        model_response=result[
            "model_response"
        ],
        success=result["success"],
        execution_time_ms=result[
            "execution_time_ms"
        ],
        error=result["error"],
    )

    db.add(scan)
    db.commit()

    return {
        "success": result["success"],
        "model_response": result[
            "model_response"
        ],
        "execution_time_ms": result[
            "execution_time_ms"
        ],
        "error": result["error"],
    }