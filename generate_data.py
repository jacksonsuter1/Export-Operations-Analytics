"""Generate fictional shipment and document records for the Power BI case study."""
import csv
from datetime import date, timedelta
from pathlib import Path
from random import Random

DATA = Path(__file__).resolve().parent / "data"
AS_OF = date(2025, 12, 31)
DOCUMENT_TYPES = ("Commercial Invoice", "Certificate of Origin", "Insurance Certificate")


def write_csv(name, headers, rows):
    with (DATA / name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)


def main():
    rng = Random(42)
    shipments, documents = [], []
    DATA.mkdir(exist_ok=True)
    for number in range(1, 1201):
        shipment_id = f"S{number:04}"
        lane = rng.choice(("US–Northern Europe", "US–East Asia", "US–South America"))
        account = rng.choice(("Account A", "Account B", "Account C", "Account D"))
        planned = date(2025, 1, 8) + timedelta(days=rng.randrange(363))
        booked = planned - timedelta(days=rng.randint(7, 21))
        deadline = planned - timedelta(days=2)
        last_accepted = deadline
        docs_complete = True
        for index, kind in enumerate(DOCUMENT_TYPES, 1):
            late_probability = 0.30 if kind == "Certificate of Origin" else 0.12
            offset = rng.randint(1, 5) if rng.random() < late_probability else -rng.randint(0, 4)
            accepted = deadline + timedelta(days=offset)
            last_accepted = max(last_accepted, accepted)
            docs_complete = docs_complete and accepted <= AS_OF
            documents.append((f"{shipment_id}-{index}", shipment_id, kind, deadline,
                              accepted if accepted <= AS_OF else ""))
        earliest_release = last_accepted + timedelta(days=1)
        disruption = timedelta(days=rng.randint(1, 6) if rng.random() < 0.10 else 0)
        departure = max(planned + disruption, earliest_release)
        shipments.append((shipment_id, account, lane, booked, planned,
                          departure if departure <= AS_OF and docs_complete else ""))
    write_csv("Shipments.csv", ("Shipment ID", "Account", "Lane", "Booking Date",
                              "Planned Departure", "Actual Departure"), shipments)
    write_csv("Documents.csv", ("Document ID", "Shipment ID", "Document Type",
                              "Due Date", "Accepted Date"), documents)


if __name__ == "__main__":
    main()
