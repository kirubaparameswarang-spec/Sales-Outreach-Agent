
from sqlalchemy.orm import Session

from models import AuditLog


def log_action(
    db: Session,
    run_id: str,
    action: str,
    prospect_name: str = None,
    details: str = None
):
    """
    Saves every workflow action to the audit_logs table.
    """

    audit_entry = AuditLog(
        run_id=run_id,
        prospect_name=prospect_name,
        action=action,
        details=details
    )

    db.add(audit_entry)
    db.commit()

    print(
        f"[AUDIT] {action} | "
        f"Prospect: {prospect_name or 'SYSTEM'}"
    )
