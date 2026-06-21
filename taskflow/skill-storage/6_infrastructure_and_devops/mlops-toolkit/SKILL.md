---
name: mlops-toolkit
description: "Machine Learning Operations: model inference (llama.cpp, vLLM), evaluation (lm-eval-harness, W&B), audio generation (AudioCraft), image segmentation (SAM), and Kaggle notebooks. Covers the full ML lifecycle from local inference to production serving."
version: 1.0.0
author: ox
---

# MLops Toolkit

Umbrella skill for all ML/AI operations. Each subsection covers one tool/domain. Load this skill when the user asks about ML model inference, evaluation, training tracking, or generative AI models.

## Subsections

### 1. LLM Inference: llama.cpp (`llama-cpp`)
Local GGUF inference + Hugging Face Hub model discovery. See `references/llama-cpp.md`.

**When:** Run local models on CPU, Apple Silicon, CUDA, ROCm, or Intel GPUs.
**Key refs:** `references/llama-cpp-hub-discovery.md`, `references/llama-cpp-quantization.md`, `references/llama-cpp-server.md`

### 2. LLM Serving: vLLM (`serving-llms-vllm`)
High-throughput LLM serving with PagedAttention, continuous batching, OpenAI API. See `references/vllm.md`.

**When:** Production LLM APIs, multi-user applications, limited GPU memory.
**Key refs:** `references/vllm-optimization.md`, `references/vllm-quantization.md`, `references/vllm-server-deployment.md`
**Also see:** `evaluating-llms-harness` for benchmarking vLLM models.

### 3. LLM Evaluation: lm-eval-harness (`evaluating-llms-harness`)
Benchmark LLMs on 60+ academic benchmarks (MMLU, GSM8K, HumanEval, TruthfulQA). See `references/lm-eval-harness.md`.

**When:** Model comparison, training progress tracking, academic evaluation.
**Key refs:** `references/lm-eval-benchmark-guide.md`, `references/lm-eval-api-evaluation.md`

### 4. Experiment Tracking: Weights & Biases (`weights-and-biases`)
Log ML experiments, sweeps, model registry, dashboards. See `references/weights-and-biases.md`.

**When:** Experiment tracking, hyperparameter sweeps, model versioning, team collaboration.
**Key refs:** `references/wandb-sweeps.md`, `references/wandb-artifacts.md`, `references/wandb-integrations.md`

### 5. Audio Generation: AudioCraft (`audiocraft-audio-generation`)
MusicGen text-to-music, AudioGen text-to-sound, EnCodec neural codec. See `references/audiocraft.md`.

**When:** Generate music from text, sound effects, audio compression.
**Key refs:** `references/audiocraft-advanced-usage.md`

### 6. Image Segmentation: SAM (`segment-anything-model`)
Zero-shot image segmentation via points, boxes, masks. See `references/segment-anything.md`.

**When:** Segment any object without task-specific training, annotation tools, object extraction.
**Key refs:** `references/segment-anything-advanced-usage.md`

### 7. Kaggle Notebooks (`kaggle-notebooks`)
Push/pull/execute notebooks via kaggle CLI, remote Ollama via Cloudflare tunnel. See `references/kaggle-notebooks.md`.

**When:** Running notebooks on Kaggle GPUs, remote inference via tunnel.
**Note:** Kaggle kernel execution is one-shot, NOT persistent. Each push triggers a fresh run.

## Shared MLops Principles

1. **Start small, scale up.** Begin with CPU/quantized models for prototyping; move to GPU/FP16 for production.
2. **Always benchmark.** Use lm-eval-harness for standardized comparisons. Don't trust anecdotal quality impressions.
3. **Track everything.** Log experiments in W&B from day one — retroactive tracking is impossible.
4. **Quantize for deployment.** Q4_K_M is the sweet spot for most use cases. Use Q5/Q6 for quality-critical paths.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
