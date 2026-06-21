---
name: kaggle-cli
description: >
---

# Kaggle CLI

## Authentication

```bash
# Browser-based OAuth login
kaggle auth login

# Or set KAGGLE_API_TOKEN environment variable
# Or place token in ~/.kaggle/access_token
```

## Command Groups

```
kaggle
├── competitions (alias: c)  — Join and submit to competitions
├── datasets (alias: d)      — Create, download, and manage datasets
├── kernels (alias: k)       — Run and manage notebooks/scripts
├── models (alias: m)        — Upload and version models
└── benchmarks (alias: b)    — Benchmark LLM models on tasks
```

## Specific Tasks

For detailed reference on specific command groups, see:

- [Benchmarks](references/benchmarks.md) — Push tasks, run against LLM models, check status, download results



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
