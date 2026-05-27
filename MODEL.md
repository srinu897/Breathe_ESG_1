# Data Model

## Tenant

Represents an organization uploading ESG data.

Fields:
- id
- name
- industry
- created_at

---

## DataSource

Represents an uploaded source file.

Fields:
- id
- tenant
- source_type
- file_name
- uploaded_at

Source Types:
- SAP
- UTILITY
- TRAVEL

---

## RawRecord

Stores parsed data before normalization.

Fields:
- id
- data_source
- raw_data
- status
- error_message

Status:
- PARSED
- FAILED

---

## ActivityRecord

Represents normalized ESG activity.

Fields:
- id
- tenant
- raw_record
- activity_type
- scope
- quantity
- unit
- normalized_quantity
- normalized_unit
- is_suspicious
- suspicious_reason
- created_at

Scopes:
- SCOPE1
- SCOPE2
- SCOPE3

---

## Review

Human review workflow.

Fields:
- id
- activity_record
- status
- reviewed_by
- reviewed_at
- comments

Status:
- PENDING
- APPROVED
- REJECTED

---

## AuditLog

Tracks all review actions.

Fields:
- id
- activity_record
- action
- performed_by
- before_data
- after_data
- created_at

Actions:
- CREATED
- UPDATED
- APPROVED
- REJECTED