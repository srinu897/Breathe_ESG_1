def normalize_unit(unit):

    if not unit:
        return None

    unit = unit.strip().lower()

    mapping = {
        "liter": "L",
        "liters": "L",
        "litre": "L",
        "litres": "L",
        "l": "L",

        "kwh": "kWh",
        "mwh": "MWh",

        "km": "KM",
        "kilometer": "KM",
        "kilometers": "KM"
    }

    return mapping.get(unit, unit.upper())