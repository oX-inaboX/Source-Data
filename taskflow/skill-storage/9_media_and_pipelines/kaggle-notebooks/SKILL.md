---
name: kaggle-notebooks
title: Kaggle Notebook Workflows
description: |
  Kaggle kernel lifecycle management — push/pull/execute notebooks via kaggle CLI,
  remote Ollama inference via Cloudflare tunnel, and architecture limitations.
  Covers: kernels push/pull, kernel-metadata.json, execution model, reconnect patterns.
triggers:
  - "kaggle notebook"
  - "kaggle kernel"
  - "kaggle push"
  - "kaggle kernels pull"
  - "kaggle ollama"
  - "run on kaggle"
---

# Kaggle Notebook Workflows

## Architecture: Critical Limitation

**Kaggle kernel execution is one-shot, NOT persistent.**

Each `kaggle kernels push` triggers a fresh server-side execution. No persistent session. Container runs once, outputs returned, then exits:

- Cloudflare tunnel started via push dies when push completes
- No reconnect workflow via re-pushing cells — each push is fresh environment
- `kaggle kernels logs/status` return 404 for user notebooks

**Workaround:** Keep browser tab open with active notebook session. The tunnel runs inside the Kaggle UI session, not via CLI push.

## Project Structure

```
/home/ox/Projects/Jynx/
  kaggle-jynx-ollama/        # Main working dir
    jynx-ollama.ipynb        # Notebook source
    kernel-metadata.json     # REQUIRED for push
```

## Setup

### 1. Install kaggle CLI (isolated venv)

```bash
python3 -m venv /home/ox/.hermes/venvs/kaggle-env
/home/ox/.hermes/venvs/kaggle-env/bin/pip install kaggle
```

### 2. Configure token

Token at `~/.kaggle/access_token` (chmod 600). CLI auto-reads — no env var needed.

### 3. Pull existing notebook

```bash
kaggle kernels pull oxinabox/jynx-ollama-qwen -p /path/to/dir
```

## Standard Push Workflow

```bash
cd /home/ox/Projects/Jynx/kaggle-jynx-ollama
# Ensure kernel-metadata.json exists (see template below)
kaggle kernels push -p .
```

### kernel-metadata.json template

```json
{
  "id": "jynx-ollama",
  "title": "Jynx Ollama",
  "code_file": "jynx-ollama.ipynb",
  "language": "python",
  "kernel_type": "notebook",
  "is_private": true,
  "enable_gpu": true,
  "enable_internet": true,
  "dataset_sources": [],
  "competition_sources": [],
  "model_sources": []
}
```

## Adding Cells (Python)

```python
import json

with open('jynx-ollama.ipynb') as f:
    nb = json.load(f)

new_cell = {
    "cell_type": "code",
    "source": ["print('hello')"],
    "metadata": {"trusted": True},
    "outputs": []
}

nb['cells'].append(new_cell)

with open('jynx-ollama.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)
```

## Ollama + Cloudflare Cell Template

For starting Ollama with a Cloudflare tunnel inside a Kaggle notebook cell:

```python
import subprocess, time, os, re

# Kill ghost processes
os.system("pkill -9 ollama 2>/dev/null")
time.sleep(2)

# Start Ollama with CORS
env = os.environ.copy()
env["OLLAMA_ORIGINS"] = "*"
env["OLLAMA_HOST"] = "0.0.0.0"
subprocess.Popen(["ollama", "serve"], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(5)

# Pull model if needed
os.system("ollama pull qwen2.5-coder:7b > /dev/null 2>&1")

# Open Cloudflare tunnel
proc = subprocess.Popen(
    ["cloudflared", "tunnel", "--url", "http://localhost:11434"],
    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
)
for line in iter(proc.stdout.readline, ""):
    match = re.search(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com", line)
    if match:
        print("TUNNEL_URL:", match.group(0))
        break
```

## Known Limitations

| Operation | User Notebooks | Competition Kernels |
|-----------|---------------|---------------------|
| `kaggle kernels pull` | ✓ Works | ✓ Works |
| `kaggle kernels push` | ✗ "Notebook not found" | ✓ Works |
| `kaggle kernels logs` | ✗ 404 | ✓ Works |
| `kaggle kernels status` | ✗ 404 | ✓ Works |
| Persistent sessions | ✗ No | ✗ No |

**`kaggle kernels push` only works reliably for competition kernels, not user-created notebooks.** For user notebooks, use the web UI (kaggle.com → Kernels → + New Notebook) to edit and run.

## Hermes Integration

- Worker model: `qwen2.5-coder:7b`
- Delegation config: `~/.hermes/config.yaml` → `delegation.model: qwen2.5-coder:7b`, `delegation.provider: custom`, `delegation.base_url: <cloudflare-url>/v1`, `delegation.api_key: ollama`
- **Deprecated:** `~/.hermes/profiles/kaggle-worker.yaml` — delegation is now config-driven, profile kept for reference only
- **Kernel metadata id** (for `kaggle kernels push/pull`): use bare slug `"jynx-ollama-qwen"` without `oxinabox/` prefix when targeting user notebooks. For competition kernels use `"username/kernel-slug"` format.

**Cloudflare URL must end with `/v1`.** Format: `https://xxx.trycloudflare.com/v1`

## Pitfalls

1. **Don't assume persistence.** Each push is a fresh run. Tunnel dies after push completes.
2. **Don't use `id` with `oxinabox/` prefix in kernel-metadata.json** for user notebooks — use bare slug `"jynx-ollama-qwen"`. Competition kernels use `"username/kernel-slug"` format.
3. **`kaggle kernels push` requires `kernel-metadata.json`** in the push directory — without it the command fails silently or with obscure errors.
4. **`-m` flag doesn't exist on `kaggle kernels push`** — use `-p` for path only.
5. **Cloudflare free tier: tunnel dies if notebook tab closes or times out.** Keep browser tab open. Re-run Cell 2 to reconnect.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
