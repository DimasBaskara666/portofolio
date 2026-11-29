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
        name: 'SQL Server (T-SQL) & PostgreSQL',
        context: 'Stored Procedures, Window Functions (LEAD, LAG, ROW_NUMBER), CTEs, and non-clustered indexing.',
      },
      {
        name: 'Python (pyodbc, pandas, pytest)',
        context: 'CLI pipeline orchestration, multi-step batch runners, and automated row reconciliation checks.',
      },
      {
        name: 'Medallion Architecture & SCD Type 2',
        context: 'Bronze-Silver-Gold table separation, Unknown Member (-1) handling, and customer history tracking.',
      },
      {
        name: 'Data Quality Quarantine & Control',
        context: 'Dual-stream validation routing malformed rows with error codes and centralized etl.pipeline_run audit logs.',
      },
      {
        name: 'Automated Batch Scheduling',
        context: 'GitHub Actions cron pipelines, SQLite WAL state snapshots, and deterministic deduplication.',
      },
    ],
  },
  {
    id: 'software-engineering',
    title: 'Software Engineering',
    pillar: 'software',
    description:
      'Modular Python applications, REST service contracts, desktop tools, and versioned delivery.',
    skills: [
      {
        name: 'Python & Application Structure',
        context: 'Typed modules, configuration-driven rules (YAML), and mocked test fixtures.',
      },
      {
        name: 'Desktop GUI (PyQt6)',
        context: 'Multithreaded QThread analysis tools built and copyrighted during BRIN research.',
      },
      {
        name: 'Backend & Containers (FastAPI, Laravel, Docker)',
        context: 'REST API design, SQLite-backed web apps, and reproducible container environments.',
      },
      {
        name: 'Version Control (Git / GitHub)',
        context: 'Branch isolation, orphan db-state snapshots, and automated CI test checks.',
      },
    ],
  },
  {
    id: 'research-ml',
    title: 'Research & Applied ML',
    pillar: 'ai',
    description:
      'Scholarly corpus engineering, neural topic modeling, and controlled ranking evaluation.',
    skills: [
      {
        name: 'Topic Modeling (BERTopic, LDA, NMF)',
        context: 'Benchmarked across 11,111 papers using coherence metrics and recommendation ranking.',
      },
      {
        name: 'Semantic Retrieval (Sentence-Transformers / SPECTER)',
        context: 'Dense embedding pipelines and cosine-similarity profile matching.',
      },
      {
        name: 'Evaluation & Data Tooling (scikit-learn, NetworkX)',
        context: 'NDCG@5, MRR, and graph centrality computation on bibliographic datasets.',
      },
    ],
  },
];
