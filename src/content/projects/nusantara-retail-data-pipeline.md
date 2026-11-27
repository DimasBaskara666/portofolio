---
title: "Nusantara Retail Data Pipeline & Warehouse"
domain: "data"
year: "2026"
status: "completed"
summary: "End-to-end Extended Medallion Data Warehouse (etl, bronze, silver, silver_quarantine, gold) built in Microsoft SQL Server (T-SQL) and Python, featuring metadata audit logging, data quality quarantine routing, SCD Type 2 lifecycle tracking, and a Kimball Star Schema serving 18,618 retail sales items."
technicalContext: "Enterprise Medallion Data Warehouse & ETL Pipeline"
metrics:
  - label: "Bronze Ingestion"
    value: "30,905 raw CSV rows across 7 POS/CRM tables"
  - label: "Quality Quarantine"
    value: "806 defective rows isolated with error codes"
  - label: "Gold Star Schema"
    value: "18,618 sales items (Rp 827M Net Revenue)"
  - label: "Orchestration & QA"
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
    label: "Control Plane & Audit Logging"
    description: "Record batch run metadata, row metrics, and TRY/CATCH execution status in centralized etl.pipeline_run tables."
    tag: "Control"
  - step: 2
    label: "Bronze RFC-4180 CSV Ingestion"
    description: "Ingest 30,905 raw POS and CRM records across 7 staging tables via updatable Views and BULK INSERT."
    tag: "Bronze"
  - step: 3
    label: "Silver Cleansing & Quarantine Routing"
    description: "Deduplicate via ROW_NUMBER(), parse mixed date formats, and divert 806 invalid records into silver_quarantine with error codes."
    tag: "Silver"
  - step: 4
    label: "Gold Star Schema & SCD Type 2"
    description: "Populate indexed Kimball Star Schema dimensions including Recursive CTE dim_date, Unknown Member (-1), and SCD Type 2 customer history."
    tag: "Gold"
  - step: 5
    label: "Executive Views & Pytest Reconciliation"
    description: "Deliver MoM growth (LAG), 80/20 Pareto, and regional ranking views validated by 6 automated pytest reconciliation checks."
    tag: "Analytics"
featured: true
---

An end-to-end Indonesian modern retail Data Warehouse built with Microsoft SQL Server and orchestrated via a modular Python (`pyodbc`) CLI runner. The pipeline demonstrates production-grade patterns including centralized execution audit logging (`etl.pipeline_run`), dual-stream Data Quality Quarantine tables rather than silent drops, point-in-time Slowly Changing Dimension (SCD Type 2) customer relocation tracking, and automated `pytest` reconciliation assertions.
