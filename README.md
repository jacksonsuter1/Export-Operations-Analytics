# Export Operations Analytics

A two-page Power BI report that helps an export coordinator compare departure reliability and identify paperwork requiring follow-up. The scenario is informed by export documentation and shipment coordination experience. All shipment and document records are synthetic.

| Report page | What it shows |
| --- | --- |
| Shipment Reliability | Booked shipments, document volume, on-time departure rate, overdue departures, open overdue documents, lane comparison, and monthly trend |
| Documentation Exceptions | Late acceptances by document type and an open overdue queue with document ID, shipment ID, due date, and lane |

## Report preview

### Shipment Reliability

![Shipment Reliability report with departure KPIs, lane comparison, and monthly trend](screenshots/screenshotsshipment-reliability.png)

### Documentation Exceptions

![Documentation Exceptions report with late acceptance counts and the open overdue queue](screenshots/screenshotsdocumentation-exceptions.png)

## Findings from the simulated data

- Of 1,182 departed shipments, 646 departed on time (54.65%). US–South America had the lowest on-time rate at 48.9%.
- Certificates of origin accounted for 375 of 663 late acceptances (56.6%). The generator deliberately assigns this document type a higher probability of missing its deadline.
- At the December 31, 2025 cutoff, six open overdue documents affected five shipments. Counting distinct shipment IDs allows the report to distinguish workload from shipment impact.

## How I built it

I used Power Query to import the shipment and document CSVs and preserve missing actual departure and acceptance dates. In Power BI, I joined Shipments to Documents by Shipment ID and linked Calendar to planned departure date for monthly analysis. I wrote DAX measures for departure reliability, historical deadline misses, and open exceptions. Both pages use a multi-select Lane slicer, a shared design, and page navigation buttons.

## Repository contents

- [Data](data/) contains 1,200 simulated shipments and 3,600 required document records.
- [Data generator](generate_data.py) recreates both CSVs with Python 3 and a fixed seed.
- [Validation notes](docs/VALIDATION.md) give baseline values and review steps.
- [Power BI style guide](docs/Export_Operations_Analytics_Style_Guide.docx) records layout, typography, and visual settings.
- [Portfolio case study](docs/PORTFOLIO_CASE_STUDY.md) contains the project write-up.

## Add the approved report assets

Place the approved report in `powerbi/Export Operations Analytics.pbix`. Put the two final page captures in `screenshots/shipment-reliability.png` and `screenshots/documentation-exceptions.png`. Capture each with the Lane slicer cleared and visual selections dismissed. Before publishing, test the packaged PBIX on a fresh path and update its CSV source paths to the bundled `data/` files if refresh still points to the original location.
