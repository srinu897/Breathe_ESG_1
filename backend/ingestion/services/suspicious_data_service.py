def check_suspicious(record):

    flags = []

    quantity = record.get(
        "quantity",
        0
    )

    try:
        quantity = float(quantity)

        if quantity < 0:
            flags.append(
                "Negative quantity"
            )

        if quantity > 100000:
            flags.append(
                "Extremely high value"
            )

    except:
        pass

    if not record.get("unit"):
        flags.append(
            "Missing unit"
        )

    return flags