---
title: "MECUT Radar"
domain: "data"
category: "work"
year: "Sep 2026"
status: "completed"
summary: "Scheduled tech-news ingestion with deduplication and deterministic filtering, stored in SQLite, alerts sent to Telegram."
rowMetric: "GitHub Actions\n183 pytest, 92% cov"
caseStudyUrl: "/work/mecut-radar/"
technicalContext: "Zero-Infrastructure Scheduled Data Ingestion Pipeline"
metrics:
  - label: "Execution schedule"
    value: "Cron every 3 hours (23 */3 * * *)"
  - label: "State persistence"
    value: "Orphan db-state Git branch (Rp0 infra)"
  - label: "Database integrity"
    value: "SQLite WAL + PRAGMA integrity_check"
  - label: "Test coverage"
    value: "183 pytest tests passed · 92% coverage"
technologies:
  - "Python"
  - "SQLite"
  - "GitHub Actions"
  - "Telegram Bot API"
  - "pytest"
  - "YAML"
githubUrl: "https://github.com/DimasBaskara666/mecut-radar"
architectureSteps:
  - step: 1
    label: "Multi-source extraction"
    description: "Pull articles and trending repositories from RSS feeds, Hacker News Firebase API, and GitHub Search API."
    tag: "Ingest"
  - step: 2
    label: "Schema normalization"
    description: "Normalize external feeds into uniform record structures with URL canonicalization and max-age cutoffs."
    tag: "Normalize"
  - step: 3
    label: "Deduplication & deterministic scoring"
    description: "Check uniqueness against persisted SQLite history and apply YAML-driven keyword weights without external LLM calls."
    tag: "Filter"
  - step: 4
    label: "SQLite WAL & Git db-state commit"
    description: "Checkpoint SQLite WAL, verify PRAGMA integrity_check, and commit a new snapshot to refs/heads/db-state when SHA256 changes."
    tag: "Persist"
  - step: 5
    label: "Telegram dispatch"
    description: "Deliver unsent qualifying items within configured notification limits while marking sent state idempotently."
    tag: "Dispatch"
featured: true
---

A lightweight technology news ingestion and alerting system designed to run at zero cloud cost on ephemeral GitHub Actions runners. State persists across runs through a dedicated orphan `db-state` Git branch containing only the compacted SQLite snapshot.
