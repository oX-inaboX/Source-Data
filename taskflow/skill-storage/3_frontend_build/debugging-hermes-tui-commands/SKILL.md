---
name: debugging-hermes-tui-commands
description: "Debug Hermes TUI: slash commands, input handling, key bindings, phantom message loops. Python gateway + Ink/TypeScript frontend."
version: 1.0.1
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [debugging, hermes-agent, tui, slash-commands, input-handling, key-bindings, phantom-messages, typescript, python]
    related_skills: [python-debugpy, node-inspect-debugger, systematic-debugging]
---

# Debugging Hermes TUI

## Overview

The Hermes TUI spans three layers — Python backend (`tui_gateway/`), JSON-RPC bridge (`tui_gateway/server.py`), and the Ink/TypeScript frontend (`ui-tui/src/`). Bugs fall into two broad categories:

1. **Slash command issues** — missing from autocomplete, works in CLI but not TUI, config persists but UI doesn't update. Almost always one layer out of sync with another.
2. **Input handling / key binding issues** — Ctrl+C doesn't interrupt, phantom messages injected, turns queue unexpectedly. Root cause is almost always in `ui-tui/src/app/useInputHandlers.ts`.

Use this skill when encountering either category.

## When to Use

- A slash command exists in one part of the codebase but doesn't work fully
- A command needs to be added to both backend and frontend
- Command autocomplete isn't working for specific commands
- Command behavior is inconsistent between CLI and TUI
- A command persists config but doesn't apply live in the TUI
- Ctrl+C / Escape doesn't interrupt as expected
- Phantom messages appear in the conversation (TUI rendering text submitted as user input)
- Turns queue unexpectedly, session stuck in a loop

## Architecture Overview

```
Python backend (hermes_cli/commands.py)     <- canonical COMMAND_REGISTRY
       │
       ▼
TUI gateway (tui_gateway/server.py)         <- slash.exec / command.dispatch
       │
       ▼
TUI frontend (ui-tui/src/app/slash/)        <- local handlers + fallthrough
```

Command definitions must be registered consistently across Python and TypeScript to work properly. The Python `COMMAND_REGISTRY` is the source of truth for: CLI dispatch, gateway help, Telegram BotCommand menu, Slack subcommand map, and autocomplete data shipped to Ink.

## Key Input Handling Code Flow

```
Ink useInput() hook
  → useInputHandlers.ts :: useInputHandlers()   (line 46)
    → key checks are ORDER-SENSITIVE — first match wins
    → isCopyShortcut()   (line 403) — copies selection, returns before interrupt
    → isCtrl('c')        (line 429) — interrupts busy session, or clears input, or exits
    → cancelOverlayFromCtrlC() (line 87) — dismisses approval/clarify/sudo overlays
```

**CRITICAL**: On Linux, `isCopyShortcut` uses Ctrl (same as the interrupt binding). If a terminal selection exists when Ctrl+C is pressed, the copy handler fires FIRST and the interrupt handler never runs. This is the most common root cause of "Ctrl+C doesn't interrupt" bugs.

## Investigation Steps

### For Slash Commands

1. **Check if the command exists in the TUI frontend:**
   ```bash
   search_files --pattern "/commandname" --file_glob "*.ts" --path ui-tui/
   search_files --pattern "/commandname" --file_glob "*.tsx" --path ui-tui/
   ```

2. **Examine the TUI command definition:**
   ```bash
   read_file ui-tui/src/app/slash/commands/core.ts
   # If not there:
   search_files --pattern "commandname" --path ui-tui/src/app/slash/commands --target files
   ```

3. **Check if the command exists in the Python backend:**
   ```bash
   search_files --pattern "CommandDef" --file_glob "*.py" --path hermes_cli/
   search_files --pattern "commandname" --path hermes_cli/commands.py --context 3
   ```

4. **Examine the gateway implementation:**
   ```bash
   search_files --pattern "complete.slash|slash.exec" --path tui_gateway/
   ```

### For Phantom Message Loops / Input Handling Bugs

1. **Check the agent log for unexpected conversation turns:**
   ```bash
   grep "conversation turn:" ~/.hermes/logs/agent.log | tail -20
   ```
   Look for `msg=` values that contain TUI rendering text (status bars, thinking panels, memory entries with timestamps like `(0.0s)` and bullet symbols like `● Memory(...)`).

2. **Check the `useInputHandlers.ts` key handler ordering:**
   ```bash
   read_file ui-tui/src/app/useInputHandlers.ts | grep -n "isCopyShortcut\|isCtrl\|cancelOverlay\|if (key\.ctrl"
   ```
   The copy handler (line ~403) must come AFTER the interrupt handler (line ~429) if the user expects Ctrl+C to interrupt while a selection is visible.

3. **Verify the key combo `isAction` vs `isCtrl` semantics:**
   - `isAction(key, ch, 'c')` → `key.ctrl` on Linux, `key.meta` on macOS
   - `isCtrl(key, ch, 'c')` → `key.ctrl` on all platforms
   - On Linux, `isCopyShortcut` and `isCtrl('c')` BOTH bind to Ctrl+C — ordering matters.

4. **Check `cancelOverlayFromCtrlC()`** (line ~87): if an overlay (approval, clarify, sudo) is active, this runs first and doesn't reach the copy or interrupt handlers at all.

## Fixes

### Fix: Missing Command Autocomplete

If a command exists in the TUI but doesn't show in autocomplete:

1. Add a `CommandDef` entry to `COMMAND_REGISTRY` in `hermes_cli/commands.py`:
   ```python
   CommandDef("commandname", "Description of the command", "Session",
              cli_only=True, aliases=("alias",),
              args_hint="[arg1|arg2|arg3]",
              subcommands=("arg1", "arg2", "arg3")),
   ```

2. Pick `cli_only` vs gateway availability carefully:
   - `cli_only=True` — only in the interactive CLI/TUI
   - `gateway_only=True` — only in messaging platforms
   - neither — available everywhere
   - `gateway_config_gate="display.foo"` — config-gated availability in the gateway

3. Ensure `subcommands` matches the expected tab-completion options shown by the TUI.

4. If the command runs server-side, add a handler in `HermesCLI.process_command()` in `cli.py`:
   ```python
   elif canonical == "commandname":
       self._handle_commandname(cmd_original)
   ```

5. For gateway-available commands, add a handler in `gateway/run.py`:
   ```python
   if canonical == "commandname":
       return await self._handle_commandname(event)
   ```

### Fix: Ctrl+C Doesn't Interrupt (Phantom Input Loop)

The root cause is the `isCopyShortcut` handler running before `isCtrl('c')` in `useInputHandlers.ts`. When a terminal selection exists, Ctrl+C copies the selected text to clipboard instead of interrupting the session. The copied TUI rendering text can then be submitted as a user message, creating a self-referential loop.

**Fix options:**

1. **Reorder handlers** (best): Move the `isCtrl('c')` interrupt block (line ~429) BEFORE the `isCopyShortcut` block (line ~403) so Ctrl+C always interrupts a busy session first. On non-macOS, only call `copySelection()` when there's NO active session turn.

2. **Guard copy with busy check**: In the `isCopyShortcut` handler, add `if (live.busy) return interruptTurn(...)` so Ctrl+C during a busy session always interrupts regardless of selection state.

3. **Mitigation for existing installs**: If a phantom message was already injected and the session is looping, the user can:
   - Ctrl+C to copy the phantom → then paste triggers another cycle
   - Best recovery: kill the TUI, start a fresh session via `hermes --tui`
   - Or: clear any terminal selection before pressing Ctrl+C

## Common Issues

1. **Command shows in TUI but not in autocomplete.** The command is defined in the TUI codebase but missing from `COMMAND_REGISTRY` in `hermes_cli/commands.py`. Autocomplete data ships from Python.

2. **Command shows in autocomplete but doesn't work.** Check the command handler in `tui_gateway/server.py` and the frontend handler in `ui-tui/src/app/createSlashHandler.ts`. If the command is local-only in Ink, it must be handled in `app.tsx` built-in branch; otherwise it falls through to `slash.exec` and must have a Python handler.

3. **Command behavior differs between CLI and TUI.** The command might have different implementations. Check both `cli.py::process_command` and the TUI's local handler. Local TUI handlers take precedence over gateway dispatch.

4. **Command persists config but doesn't apply live.** For TUI-local commands, updating `config.set` is not enough. Also patch the relevant nanostore state immediately (usually `patchUiState(...)`) and pass any new state through rendering components. Example: `/details collapsed` must update live detail visibility, not just save `details_mode`; in-session global `/details <mode>` may need a separate command-override flag so live commands can override built-in section defaults while startup/config sync preserves default-expanded thinking/tools behavior.

5. **Gateway dispatch silently ignores the command.** The gateway only dispatches commands it knows about. Check `GATEWAY_KNOWN_COMMANDS` (derived from `COMMAND_REGISTRY` automatically) includes the canonical name. If the command is `cli_only` with a `gateway_config_gate`, verify the gated config value is truthy.

6. **Phantom input loop — agent keeps receiving TUI rendering as user messages.**
   - **Symptom**: TUI shows "queued: ... interrupted" in a loop; agent.log shows `conversation turn: msg='"User wants approval") (0.0s) ● Memory(...'` or similar TUI rendering text.
   - **Root cause**: `isCopyShortcut` in `useInputHandlers.ts` (line ~403) fires before `isCtrl('c')` (line ~429). On Linux, both use Ctrl+C. When a terminal selection exists (e.g. from a thinking panel), Ctrl+C copies the selected text to clipboard instead of interrupting the session.
   - **Fix**: Reorder the key handlers so interrupt beats copy, or guard copy with a `!live.busy` condition.

## Debugging Tactics

When surface-level inspection doesn't reveal the bug:

- **Python side hangs or misbehaves:** use the `python-debugpy` skill to break inside `_SlashWorker.exec` or the command handler. `remote-pdb` set at the handler entry is the fastest path.
- **Ink side not reacting:** use the `node-inspect-debugger` skill to break in `app.tsx`'s slash dispatch or the local command branch. `sb('dist/app.js', <line>)` after `npm run build`.
- **Registry mismatch / unclear which side is wrong:** compare the canonical `COMMAND_REGISTRY` entry against the TUI's local command list side-by-side.
- **Phantom message / looping turn:** check agent.log for garbled `msg=` values in `conversation turn` entries. If they contain TUI rendering text (memory entries, timestamps, bullet points), trace to `useInputHandlers.ts` key handler ordering. The fix is almost always `isCopyShortcut` beating `isCtrl('c')`.

## Pitfalls

- Don't forget to set the appropriate category for the command in `CommandDef` (e.g., "Session", "Configuration", "Tools & Skills", "Info", "Exit")
- Make sure any aliases are properly registered in the `aliases` tuple — no other file changes are needed, everything downstream (Telegram menu, Slack mapping, autocomplete, help) derives from it
- For commands with subcommands, ensure the `subcommands` tuple in `CommandDef` matches what's in the TUI code
- `cli_only=True` commands won't work in gateway/messaging platforms — unless you add a `gateway_config_gate` and the gate is truthy
- After adding live UI state, search every consumer of the old prop/helper and thread the new state through all render paths, not just the active streaming path. TUI detail rendering has at least two important paths: live `StreamingAssistant`/`ToolTrail` and transcript/pending `MessageLine` rows. A `/clean` pass should explicitly check both.
- Rebuild the TUI (`npm --prefix ui-tui run build`) before testing — tsx watch mode may lag on first launch
- **Key handler ordering matters**: `useInputHandlers.ts` uses `useInput()` with sequential `if` checks. On Linux, `isCopyShortcut` and `isCtrl('c')` both match Ctrl+C. Whichever check comes first wins. Always verify the physical key press, not the intended action.
- **Terminal selection vs. input selection**: The TUI's `terminal.hasSelection` checks for OS-level terminal selection (mouse drag across the screen), NOT text selection within the text input widget. A selection anywhere in the terminal window affects Ctrl+C behavior.

## References

- `references/phantom-input-loop.md` — session transcript: reproduction recipe, agent.log traces, and fix details for the phantom message loop bug
- `references/403-nvidia-title-generation-fix.md` — session transcript: 403 from NVIDIA API for title_generation

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


After fixing:

1. Rebuild the TUI: `npm --prefix ui-tui run build`
2. Run the TUI and test the command: `hermes --tui`
3. Type `/` and verify the command appears in autocomplete suggestions with the expected description and args hint.
4. Execute the command and confirm:
   - Expected behavior fires
   - Any persisted config updates correctly
   - Live UI state reflects the change immediately (not just after restart)
5. If the command is also gateway-available, test it from at least one messaging platform.
6. **For input handling fixes**: verify Ctrl+C interrupts a busy session even when a terminal selection (mouse drag) is active. Trigger a long-running agent task, select some screen text, press Ctrl+C — the session should interrupt, not copy.