import type { CompetencyGroup } from '../types';

export const competencies: CompetencyGroup[] = [
  {
    id: 'data-engineering',
    title: 'Data Engineering',
    pillar: 'data',
    description:
      'Automated batch ingestion, schema conformance, quarantine error isolation, and dimensional warehousing.',
    skills: [
      {
        name: 'SQL Server (T-SQL), PostgreSQL & MySQL',
        context: 'Stored procedures, CTEs, window functions (LEAD, LAG, ROW_NUMBER), non-clustered indexing, and SSMS.',
      },
      {
        name: 'Medallion Architecture & Kimball Modeling',
        context: 'Bronze-Silver-Gold table separation, SCD Type 2 history tracking, and unknown member (-1) fallbacks.',
      },
      {
        name: 'Data Quality Quarantine & Audit Control',
        context: 'Dual-stream validation routing malformed rows with error codes and centralized etl.pipeline_run audit logs.',
      },
      {
        name: 'Python ETL & Verification (pyodbc, pandas, pytest)',
        context: 'CLI pipeline orchestration, multi-step batch runners, SQLite WAL checkpointing, and automated row reconciliation checks.',
      },
      {
        name: 'Batch Scheduling & CLI (GitHub Actions, Linux)',
        context: 'Cron ingestion workflows, YAML rule configuration, and deterministic orphan db-state snapshots.',
      },
    ],
  },
  {
    id: 'software-engineering',
    title: 'Software Engineering',
    pillar: 'software',
    description:
      'Modular Python applications, desktop analysis tools, web deployments, and versioned delivery.',
    skills: [
      {
        name: 'Python Desktop GUI (PyQt6)',
        context: 'Multithreaded QThread analysis application (Collab Identifier) built and copyrighted (HKI EC002025156074) during BRIN research.',
      },
      {
        name: 'Web Backend (Laravel & SQLite)',
        context: 'Responsive web application built and deployed to production during internship at Enclave.',
      },
      {
        name: 'Version Control & Testing (Git / GitHub)',
        context: 'Branch isolation, mocked pytest fixtures, and automated CI test verification.',
      },
    ],
  },
  {
    id: 'research-ml',
    title: 'Research & Applied NLP',
    pillar: 'ai',
    description:
      'Scholarly corpus engineering, neural topic modeling, and controlled ranking evaluation.',
    skills: [
      {
        name: 'Topic Modeling & Semantic Retrieval',
        context: 'BERTopic, LDA, NMF, and Sentence-Transformers (SPECTER) benchmarked across 11,111 papers (IEEE IC3INA 2026 Best Paper).',
      },
      {
        name: 'Evaluation & Graph Analytics (scikit-learn, NetworkX)',
        context: 'NDCG@5, MRR, and co-authorship centrality metrics for Scopus bibliographic datasets (Library Hi Tech, Scopus Q1).',
      },
    ],
  },
];
