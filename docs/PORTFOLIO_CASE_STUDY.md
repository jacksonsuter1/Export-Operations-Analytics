# Export Operations Analytics

**Power BI, Power Query, DAX, Python**

Export coordinators need to know which lanes have recurring departure delays and which open documents require immediate follow-up. I built a two-page Power BI report to answer both questions using 1,200 simulated shipments and 3,600 document records.

- **Shipment Reliability** compares on-time departure rates across lanes and planned months. It tracks overdue departures separately so open shipments are visible.
- **Documentation Exceptions** compares historical late acceptances by document type and highlights the open queue at the reporting cutoff. The table identifies the exact documents and shipments needing follow-up.

I built a one-to-many shipment-to-document model, added a calendar keyed to planned departure, and wrote DAX measures to distinguish past deadline misses from open exceptions. The report uses a multi-select Lane slicer on each page. I reconciled the metrics against the source counts and checked the interactions across both pages.

In the simulation, 646 of 1,182 departed shipments were on time (54.65%). Certificates of origin accounted for 375 of 663 late acceptances, and six open overdue documents affected five shipments. The dataset was generated for this demonstration and includes a deliberately higher late probability for certificates of origin.

## Suggested portfolio card copy

A two-page Power BI report that compares export departure reliability across lanes and turns documentation exceptions into a prioritized follow-up queue.
