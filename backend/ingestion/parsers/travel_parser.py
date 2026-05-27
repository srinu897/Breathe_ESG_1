import pandas as pd


def parse_travel_file(file):

    df = pd.read_csv(file)

    records = []

    for _, row in df.iterrows():

        records.append({
            "activity_type": "TRAVEL",
            "quantity": row.get(
                "distance",
                row.get(
                    "quantity",
                    0
                )
            ),
            "unit": row.get(
                "unit",
                "KM"
            )
        })

    return records