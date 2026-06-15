from dataclasses import dataclass


@dataclass
class TargetConfig:
    webhook_id: str
    account_name: str
    resource_name: str