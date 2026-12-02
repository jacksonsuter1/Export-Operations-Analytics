# Validation

Reporting cutoff is December 31, 2025. The source data contains simulated records. Expected values below apply with the Lane slicer clear.

| Measure | Expected |
| --- | ---: |
| Shipments booked | 1,200 |
| Required documents | 3,600 |
| Departed shipments | 1,182 |
| On-time departures | 646 |
| On-time departure rate | 54.65% |
| Overdue departures | 2 |
| Documents accepted late | 663 |
| Open overdue documents | 6 |
| Shipments with overdue documents | 5 |

On-time departures have a recorded actual departure on or before the planned date. The denominator is shipments with a recorded actual departure. The monthly chart groups shipments by planned departure month and displays 2025. An open departure or document is overdue when its planned or due date is before the cutoff and its actual or accepted date is missing. The overdue document queue uses per-document rows, so two rows for S0609 contribute one affected shipment. Late acceptance counts by type are 375 for Certificate of Origin, 151 for Insurance Certificate, and 137 for Commercial Invoice.

## Release checks

- Confirm the unfiltered KPIs and the six queue rows.
- Select two lanes on each page, confirm the relevant visuals respond, then clear the slicers.
- Confirm the historical late-acceptance bar selection leaves the open queue intact.
- Test both page navigation buttons in Desktop and check text fits in cards, dropdowns, and the queue.
- Open the packaged report from a fresh path and verify refresh with the included CSVs.
