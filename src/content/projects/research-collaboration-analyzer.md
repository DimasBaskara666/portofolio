---
title: "Research collaboration network analyzer"
domain: "software"
category: "research"
year: "Apr 2025"
summary: "PyQt6 desktop app for co-authorship network analysis with NetworkX and registered software copyright."
rowMetric: "HKI EC002025156074\nPrivate case study"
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
