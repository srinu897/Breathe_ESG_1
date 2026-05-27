import pandas as pd


def parse_utility_file(file):

    df = pd.read_csv(file)

    records = []

    for _, row in df.iterrows():

        records.append({
            "activity_type": "ELECTRICITY",
            "quantity": row.get(
                "quantity",
                row.get(
                    "consumption",
                    0
                )
            ),
            "unit": row.get(
                "unit",
                "kWh"
            )
        })

    return records