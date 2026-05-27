from ingestion.utils.unit_converter import (
    normalize_unit
)


def normalize_record(record):

    normalized = record.copy()

    quantity = normalized.get(
        "quantity",
        0
    )

    try:

        normalized["quantity"] = float(
            quantity
        )

    except Exception:

        normalized["quantity"] = 0

    if "unit" in normalized:

        normalized["unit"] = normalize_unit(
            normalized["unit"]
        )

    return normalized