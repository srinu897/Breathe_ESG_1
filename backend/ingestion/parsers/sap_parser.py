import pandas as pd


GERMAN_MAPPING = {
    "Werk": "plant_code",
    "Menge": "quantity",
    "Einheit": "unit",
    "Buchungsdatum": "posting_date"
}


def parse_sap_file(file):

    df = pd.read_csv(file)

    df.rename(
        columns=GERMAN_MAPPING,
        inplace=True
    )

    records = []

    for _, row in df.iterrows():

        records.append({
            "activity_type": "FUEL",
            "quantity": row.get(
                "quantity",
                0
            ),
            "unit": row.get(
                "unit",
                "L"
            ),
            "plant_code": row.get(
                "plant_code"
            ),
            "posting_date": row.get(
                "posting_date"
            )
        })

    return records