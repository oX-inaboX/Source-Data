---
name: debugging-tools
description: "Debug Python (pdb + debugpy) and Node.js (node inspect + CDP). Use when you need breakpoints, step-through debugging, post-mortem analysis, or remote attach to running processes."
version: 2.0.0
author: Hermes Agent (consolidated from python-debugpy, node-inspect-debugger, systematic-debugging)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [debugging, python, nodejs, pdb, debugpy, breakpoints, troubleshooting]
---

# Debugging Tools

Debug Python and Node.js applications with breakpoints, step-through, post-mortem, and remote attach.

## §1 Systematic Debugging Process

**Iron law:** NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST.

### Phase 1: Root Cause Investigation
1. Read error messages carefully — they often contain the exact solution
2. Reproduce consistently — exact steps, every time
3. Check recent changes — `git log --oneline -10`, `git diff`
4. Gather evidence — log data at each component boundary
5. Trace data flow — find where the bad value originates

### Phase 2: Pattern Analysis
1. Find working examples in the same codebase
2. Compare against references — what's different?
3. Understand dependencies and assumptions

### Phase 3: Hypothesis and Testing
1. Form a single hypothesis: "I think X is the root cause because Y"
2. Test minimally — one variable at a time
3. Verify before continuing

### Phase 4: Implementation
1. Create failing test case
2. Implement single fix
3. Verify fix + full test suite
4. **Rule of Three:** If 3+ fixes failed, question the architecture

**Red flags:** "Quick fix for now", "just try changing X", "skip the test" → STOP, return to Phase 1.

## §2 Python Debugging (pdb + debugpy)

### pdb Quick Reference

| Command | Action |
|---------|--------|
| `n` / `s` / `r` | next / step into / return |
| `c` | continue |
| `l` / `ll` | list source / full function |
| `w` | where (stack trace) |
| `p expr` / `pp expr` | print / pretty-print |
| `b file:line` | set breakpoint |
| `interact` | full Python REPL in current scope |
| `q` | quit |

### Recipe: Local breakpoint
```python
def compute(x, y):
    breakpoint()  # drops into pdb here
    return result
```

### Recipe: pytest debugging
```bash
# Drop to pdb on failure (disable xdist!)
python -m pytest tests/test.py::test_name --pdb -p no:xdist
```

### Recipe: Post-mortem
```python
import pdb, sys
try:
    run_the_thing()
except Exception:
    pdb.post_mortem(sys.exc_info()[2])
```

### Recipe: Remote debug with debugpy
```python
import debugpy
debugpy.listen(("127.0.0.1", 5678))
debugpy.wait_for_client()
debugpy.breakpoint()
```

**Attach to running process:**
```bash
python -m debugpy --listen 127.0.0.1:5678 --pid <pid>
```

**Alternative: remote-pdb** (simpler for terminal agents):
```bash
pip install remote-pdb
```
```python
from remote_pdb import set_trace
set_trace(host="127.0.0.1", port=4444)
# Then: nc 127.0.0.1 4444
```

### Python Pitfalls
- pdb under pytest-xdist silently does nothing — use `-p no:xdist`
- `breakpoint()` in CI/non-TTY hangs the process
- `PYTHONBREAKPOINT=0` disables all breakpoints
- Attach to PID fails on hardened kernels (`ptrace_scope=1`)

## §3 Node.js Debugging (node inspect + CDP)

### node inspect Quick Reference

```bash
node inspect script.js           # launch paused
node inspect -p <pid>           # attach to running process
node --inspect-brk script.js    # pause on first line
kill -SIGUSR1 <pid>            # enable inspector on running process
```

| Command | Action |
|---------|--------|
| `c` / `n` / `s` / `o` | continue / next / step / out |
| `sb('file.js', 42)` | set breakpoint |
| `bt` | backtrace |
| `repl` | REPL in current scope |
| `exec expr` | evaluate expression |

### CDP Scripting (chrome-remote-interface)
```bash
npm i -g chrome-remote-interface
node --inspect-brk=9229 target.js &
node /tmp/cdp-debug.js
```

### Node.js Pitfalls
- `--inspect` vs `--inspect-brk`: use `-brk` to pause before any code runs
- Sourcemap line numbers: `node inspect` CLI doesn't follow sourcemaps
- Port collisions: use `--inspect=0` for random port
- Child processes: `NODE_OPTIONS='--inspect-brk'` propagates to children

## §4 Debugging Hermes-Specific Processes

### Tests
```bash
python -m pytest tests/test.py --pdb -p no:xdist
```

### Gateway (long-lived)
Use `remote-pdb` at a handler, or `debugpy` with `--wait-for-client`.

### TUI (Ink + tsx)
```bash
cd ui-tui
node --inspect-brk dist/entry.js
# In another terminal: node inspect -p <pid>
```


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
