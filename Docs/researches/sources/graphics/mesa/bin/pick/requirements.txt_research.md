# Research: sources/graphics/mesa/bin/pick/requirements.txt

Source group: `group-020576-899d0ecc8873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/bin/pick/__init__.py`
- **Purpose:** Package marker for `bin.pick`; currently empty.
- **Important symbols/configuration:** None.
- **Dependencies:** None.
- **Integration role:** Enables relative imports like `from . import core`/`ui`.
- **Risks:** None directly; behavior is fully defined by sibling modules.
- **Study notes:** Safe to ignore for logic tracing.

### FILE: `sources/graphics/mesa/bin/pick/core.py`
- **Purpose:** Core model/state logic for Mesa stable-pick workflow: commit discovery, nomination inference, persistence, and git operations.
- **Important symbols/configuration:** `Commit`, `NominationType`, `Resolution`, regexes `IS_FIX`/`IS_CC`/`IS_REVERT`/`IS_BACKPORT`, globals `SEM` (async concurrency cap), `COMMIT_LOCK` (serialize git writes), `pick_status_json` (`.pick_status.json` at git toplevel).
- **Dependencies:** `asyncio`, `subprocess`, `pathlib`, `json`, `re`, `attr`, `packaging.version.Version`, git CLI availability and repo context.
- **Integration role:** Backend used by `ui.py`; `ui` calls `load/save`, `get_new_commits`, `gather_commits`, and `Commit` actions (`apply`, `denominate`, `backport`, notes updates).
- **Risks:** Module import runs `git rev-parse --show-toplevel`; fails outside git repo. Heavy reliance on fire-and-forget `asyncio.ensure_future` (possible lost errors). `save()` assumes non-empty commits (`commits[0]`). `get_new_commits` assumes `main` has upstream. Cherry-pick failure handling notes “tree still dirty” in comment.
- **Study notes:** Nomination precedence is FIXES > BACKPORT > CC > REVERT. `resolve_fixes` has ordering-sensitive logic (reverse pass plus revert cancellation) that affects staged chains.

### FILE: `sources/graphics/mesa/bin/pick/core_test.py`
- **Purpose:** Unit/async tests for serialization, regex parsing, nomination resolution, fix-chain resolution, and git helper behavior.
- **Important symbols/configuration:** `FakeSubprocess` mock object for async subprocess calls; extensive pytest async tests for precedence and edge cases in tag parsing.
- **Dependencies:** `pytest`, `unittest.mock`, `textwrap`, `attr`, module under test `core`.
- **Integration role:** Guards core policy correctness, especially parsing and nomination behavior used by UI update flow.
- **Risks:** Some tests depend on specific git history assumptions (`88f3b89...` existing). Mocking bypasses real git side effects, so integration issues may still slip.
- **Study notes:** Tests clearly encode intended regex acceptance (quoted versions, multi-version tags, multiple Backport-to lines) and nomination precedence rules.

### FILE: `sources/graphics/mesa/bin/pick/requirements.txt`
- **Purpose:** Pins runtime/test-adjacent third-party deps for pick tool.
- **Important symbols/configuration:** `attrs==25.4.0`, `packaging==26.0`, `urwid==3.0.3`.
- **Dependencies:** Python environment with exact pinned versions.
- **Integration role:** Matches imports in `core.py` (`attr`, `packaging`) and `ui.py` (`urwid`).
- **Risks:** Strict pins can conflict with broader repo environment; no explicit pytest pin here despite tests requiring it.
- **Study notes:** Versions are modern and explicit, aiding reproducibility.

### FILE: `sources/graphics/mesa/bin/pick/ui.py`
- **Purpose:** Terminal UI (urwid) orchestrating review and application of nominated commits.
- **Important symbols/configuration:** `UI` manager class, widgets `CommitList`, `CommitWidget`, `FocusAwareEdit`, color `PALETTE`, keybindings (`q/u/a/c/d/b`), notes-focus callback that triggers commit note persistence.
- **Dependencies:** `urwid`, `asyncio`, `itertools`, `textwrap`, `attr`, and `core` backend.
- **Integration role:** Frontend controller: reads `VERSION`, fetches and classifies commits via `core`, renders actionable list, executes cherry-pick/denominate/backport flows, and persists status.
- **Risks:** Assumes `VERSION` exists and format is parseable. Uses many `asyncio.ensure_future` calls without centralized error handling. `add()` raises runtime error if SHA not found in tracked commit lists. UI state and git state coupling is tight; conflict flows require manual external git steps.
- **Study notes:** `git_lock` in UI plus `COMMIT_LOCK` in core create layered serialization around mutable git operations; this is central to avoiding concurrent repository mutations.

