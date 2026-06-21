---
name: mlops-toolkit
description: Machine Learning Operations: model inference (llama.cpp, vLLM), evaluation (lm-eval-harness, W&B), audio generation (AudioCraft), image segmentation (SAM), and Kaggle notebooks. Covers the full ML lifecycle from local inference to production serving.
---

# MLops Toolkit

## Shared MLops Principles

1. **Start small, scale up.** Begin with CPU/quantized models for prototyping; move to GPU/FP16 for production.
2. **Always benchmark.** Use lm-eval-harness for standardized comparisons. Don't trust anecdotal quality impressions.
3. **Track everything.** Log experiments in W&B from day one — retroactive tracking is impossible.
4. **Quantize for deployment.** Q4_K_M is the sweet spot for most use cases. Use Q5/Q6 for quality-critical paths.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
