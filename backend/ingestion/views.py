from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import (
    MultiPartParser,
    FormParser
)

from tenants.models import Tenant

from .models import (
    DataSource,
    RawRecord
)

from .parsers.sap_parser import (
    parse_sap_file
)

from .parsers.utility_parser import (
    parse_utility_file
)

from .parsers.travel_parser import (
    parse_travel_file
)

from .services.validation_service import (
    validate_record
)

from .services.normalization_service import (
    normalize_record
)

from activities.services.activity_service import (
    create_activity_record
)


class UploadView(APIView):

    parser_classes = (
        MultiPartParser,
        FormParser
    )

    def post(self, request):

        tenant_id = request.data.get(
            "tenant_id"
        )

        source_type = request.data.get(
            "source_type"
        )

        uploaded_file = request.FILES.get(
            "file"
        )

        # -------------------------
        # Validation
        # -------------------------

        if not tenant_id:
            return Response(
                {
                    "error":
                    "tenant_id is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if not source_type:
            return Response(
                {
                    "error":
                    "source_type is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if not uploaded_file:
            return Response(
                {
                    "error":
                    "file is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # -------------------------
        # Auto Create Tenant
        # -------------------------

        try:

            tenant, created = Tenant.objects.get_or_create(
                id=int(tenant_id),
                defaults={
                    "name": f"Tenant-{tenant_id}",
                    "industry": "Unknown"
                }
            )

        except ValueError:

            return Response(
                {
                    "error":
                    "Invalid tenant ID"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # -------------------------
        # Create Data Source
        # -------------------------

        data_source = DataSource.objects.create(
            tenant=tenant,
            source_type=source_type,
            file_name=uploaded_file.name
        )

        # -------------------------
        # Parse Uploaded File
        # -------------------------

        try:

            if source_type == "SAP":

                records = parse_sap_file(
                    uploaded_file
                )

            elif source_type == "UTILITY":

                records = parse_utility_file(
                    uploaded_file
                )

            elif source_type == "TRAVEL":

                records = parse_travel_file(
                    uploaded_file
                )

            else:

                return Response(
                    {
                        "error":
                        "Invalid source_type. Use SAP, UTILITY, or TRAVEL."
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

        except Exception as e:

            return Response(
                {
                    "error":
                    f"File parsing failed: {str(e)}"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # -------------------------
        # Process Records
        # -------------------------

        success_count = 0
        failed_count = 0

        for record in records:

            try:

                errors = validate_record(
                    record
                )

                normalized = normalize_record(
                    record
                )

                raw_record = RawRecord.objects.create(
                    data_source=data_source,
                    raw_data=normalized,
                    status="FAILED"
                    if errors
                    else "PARSED",
                    error_message=", ".join(errors)
                )

                if not errors:

                    create_activity_record(
                        tenant=tenant,
                        raw_record=raw_record,
                        normalized_data=normalized
                    )

                    success_count += 1

                else:

                    failed_count += 1

            except Exception as e:

                RawRecord.objects.create(
                    data_source=data_source,
                    raw_data=record,
                    status="FAILED",
                    error_message=str(e)
                )

                failed_count += 1

        # -------------------------
        # Response
        # -------------------------

        return Response(
            {
                "message": "Upload completed",
                "tenant_id": tenant.id,
                "tenant_name": tenant.name,
                "source_type": source_type,
                "total_records": len(records),
                "successful_records": success_count,
                "failed_records": failed_count
            },
            status=status.HTTP_201_CREATED
        )