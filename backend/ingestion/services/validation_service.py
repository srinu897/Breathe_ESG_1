def validate_record(record):

    errors = []

    if not record:

        errors.append(
            "Empty record"
        )

    if "quantity" in record:

        try:

            float(
                record["quantity"]
            )

        except Exception:

            errors.append(
                "Invalid quantity"
            )

    return errors