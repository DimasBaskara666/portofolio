---
title: "Topic modeling and researcher recommendation"
domain: "ai"
category: "research"
year: "2025 - 2026"
status: "completed"
summary: "Thesis benchmark of BERTopic, LDA and NMF across 11,111 papers. Won Best Paper at IEEE IC3INA 2026."
rowMetric: "11,111 papers\nNDCG@5 0.736"
technicalContext: "Undergraduate Thesis & IEEE IC3INA 2026 Best Paper"
metrics:
  - label: "Evaluated corpus"
    value: "11,111 publications (3,257 researchers)"
  - label: "Test split"
    value: "652 held-out researchers"
  - label: "Top model"
    value: "BERTopic (NDCG@5: 0.736, MRR: 0.809)"
  - label: "Highest coherence"
    value: "NMF (0.687 coherence, 18.8s runtime)"
technologies:
  - "Python"
  - "scikit-learn"
  - "BERTopic"
  - "Sentence-Transformers"
  - "pandas"
  - "NumPy"
githubUrl: "https://github.com/DimasBaskara666/researchers_placement"
architectureSteps:
  - step: 1
    label: "Corpus extraction & preprocessing"
    description: "Extracted and prepared 11,111 publication documents from 3,257 researchers across 12 computer science research groups."
    tag: "Ingest"
  - step: 2
    label: "Topic modeling benchmark"
    description: "Evaluated LDA, NMF, and BERTopic with SPECTER embeddings under matching experimental splits."
    tag: "Model"
  - step: 3
    label: "Cosine similarity ranking & evaluation"
    description: "Ranked research group compatibility for 652 held-out researchers across 13 ranking metrics."
    tag: "Evaluate"
featured: false
---

Controlled comparison evaluating statistical and neural topic modeling methods for researcher-to-research-group placement across 11,111 scholarly records.
