from activities.models import ActivityRecord

from ingestion.services.suspicious_data_service import (
    check_suspicious
)

from review.models import Review

from audit.services.audit_service import (
    create_audit_log
)


def determine_scope(activity_type):

    mapping = {
        "FUEL": "SCOPE1",
        "ELECTRICITY": "SCOPE2",
        "TRAVEL": "SCOPE3",
        "PROCUREMENT": "SCOPE3",
    }

    return mapping.get(
        activity_type,
        "SCOPE3"
    )


def create_activity_record(
    tenant,
    raw_record,
    normalized_data
):

    activity_type = normalized_data.get(
        "activity_type",
        "PROCUREMENT"
    )

    flags = check_suspicious(
        normalized_data
    )

    activity = ActivityRecord.objects.create(
        tenant=tenant,
        raw_record=raw_record,
        activity_type=activity_type,
        scope=determine_scope(activity_type),

        quantity=float(
            normalized_data.get(
                "quantity",
                0
            )
        ),

        unit=normalized_data.get(
            "unit",
            ""
        ),

        normalized_quantity=float(
            normalized_data.get(
                "quantity",
                0
            )
        ),

        normalized_unit=normalized_data.get(
            "unit",
            ""
        ),

        is_suspicious=len(flags) > 0,

        suspicious_reason=", ".join(flags)
    )

    # Create Review
    Review.objects.create(
        activity_record=activity
    )

    # Create Audit Log
    create_audit_log(
        activity_record=activity,
        action="CREATED",
        performed_by="SYSTEM",
        after_data={
            "activity_type": activity.activity_type,
            "scope": activity.scope,
            "quantity": activity.quantity,
            "unit": activity.unit
        }
    )

    return activity