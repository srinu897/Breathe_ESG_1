from audit.models import AuditLog


def create_audit_log(
    activity_record,
    action,
    performed_by,
    before_data=None,
    after_data=None
):

    return AuditLog.objects.create(
        activity_record=activity_record,
        action=action,
        performed_by=performed_by,
        before_data=before_data,
        after_data=after_data
    )