---
title: "Nusantara Retail Data Pipeline & Warehouse"
domain: "data"
category: "work"
year: "Nov 2026"
status: "completed"
summary: "Medallion warehouse on SQL Server with a quarantine branch, SCD Type 2 customers and a Kimball star schema."
rowMetric: "30,905 rows in\n806 held, 6/6 tests"
caseStudyUrl: "/work/nusantara-retail/"
technicalContext: "Extended Medallion Data Warehouse & ETL Pipeline"
metrics:
  - label: "Bronze ingestion"
    value: "30,905 raw CSV rows across 7 tables"
  - label: "Silver quarantine"
    value: "806 defective rows held with error codes"
  - label: "Gold star schema"
    value: "18,618 sales items (Rp 827M net revenue)"
  - label: "Execution and QA"
    value: "~4s Python CLI runtime · 6/6 pytest passed"
technologies:
  - "Microsoft SQL Server"
  - "T-SQL"
  - "Python"
  - "pyodbc"
  - "pytest"
  - "Kimball Star Schema"
  - "SCD Type 2"
githubUrl: "https://github.com/DimasBaskara666/nusantara-retail-data-pipeline"
architectureSteps:
  - step: 1
    label: "Control plane & audit logging"
    description: "Record batch run metadata, row counts, and TRY/CATCH execution state in etl.pipeline_run."
    tag: "Control"
  - step: 2
    label: "Bronze RFC-4180 CSV ingestion"
    description: "Ingest 30,905 raw POS and CRM records across 7 staging tables via updatable views and BULK INSERT."
    tag: "Bronze"
  - step: 3
    label: "Silver cleansing & quarantine routing"
    description: "Deduplicate 160 rows via ROW_NUMBER(), parse dates with TRY_CONVERT, and divert 806 invalid rows into silver_quarantine."
    tag: "Silver"
  - step: 4
    label: "Gold star schema & SCD Type 2"
    description: "Populate Kimball star dimensions including recursive CTE dim_date, unknown member (-1), and LEAD()-tracked dim_customer."
    tag: "Gold"
  - step: 5
    label: "Serving views & pytest reconciliation"
    description: "Expose MoM revenue growth (LAG), 80/20 Pareto, holiday, and regional store views verified by 6 pytest checks."
    tag: "Analytics"
featured: true
---

An Indonesian modern retail data warehouse built with Microsoft SQL Server and orchestrated by a Python (`pyodbc`) CLI runner. Every bronze row is accounted for across clean silver tables, `silver_quarantine`, and deduplication, rather than letting silent drops distort downstream totals.
