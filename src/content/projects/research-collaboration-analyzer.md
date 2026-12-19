---
title: "Collab Identifier: research collaboration network analyzer"
domain: "software"
category: "research"
year: "Jun 2025"
status: "completed"
summary: "PyQt6 desktop app for co-authorship network analysis with NetworkX, published in Library Hi Tech (Scopus Q1) and registered under HKI copyright."
rowMetric: "HKI EC002025156074\nScopus Q1 journal"
liveUrl: "https://doi.org/10.1108/LHT-08-2025-0202"
technicalContext: "Desktop Application / BRIN Internship"
metrics:
  - label: "Architecture"
    value: "PyQt6 Desktop GUI"
  - label: "Concurrency"
    value: "QThread Worker Pools"
  - label: "Copyright"
    value: "HKI No. EC002025156074"
technologies:
  - "Python"
  - "PyQt6"
  - "NetworkX"
  - "pandas"
  - "Matplotlib"
architectureSteps:
  - step: 1
    label: "Bibliographic dataset parsing"
    description: "Load Scopus CSV and JSON exports with schema validation."
    tag: "Ingest"
  - step: 2
    label: "Multithreaded graph analytics"
    description: "Compute degree, betweenness, and closeness centrality in QThread background workers."
    tag: "Compute"
featured: false
---

Modular desktop application developed during the BRIN PRSDI research internship for co-authorship graph modeling and institutional collaboration inspection.
