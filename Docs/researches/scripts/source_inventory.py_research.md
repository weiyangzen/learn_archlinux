# Research: scripts/source_inventory.py

## Purpose
Computes an approximate inventory of text and code lines for each git submodule in this repository. It is positioned as a study/estimation tool rather than strict SLOC accounting.

## Important Symbols / Config
- `ROOT = pathlib.Path(__file__).resolve().parents[1]`: repository root anchor.
- `CODE_EXTENSIONS`: broad extension allowlist for source-like/code-like files.
- `CODE_NAMES`: filename-based code/config identifiers (e.g., `Makefile`, `Kconfig`, `Dockerfile`).
- `BINARY_EXTENSIONS`: extension denylist for likely binary/blob assets.
- `EXCLUDED_PATH_PARTS = {"pc-bios"}`: explicit path fragment exclusion.
- `run(args, cwd=ROOT)`: subprocess wrapper returning decoded stdout.
- `submodule_paths()`: reads `.gitmodules` via `git config --file .gitmodules --get-regexp path`.
- `is_text(path)`: probes first 8192 bytes; rejects NUL-containing data and decode failures.
- `count_lines(path)`: counts physical newline records using binary iteration.
- `should_skip_binary(path)`: path-part exclusion + suffix denylist.
- `main()`: iterates submodules, collects `git ls-files -z`, computes per-submodule metrics, prints tab-separated table + TOTAL row.

## Dependencies
- Python 3 runtime.
- Git CLI available in PATH.
- Presence of `.gitmodules` and initialized submodule working trees.
- File readability within submodule paths.

## Integration Role
- Feeds repository research/planning by quantifying scope across submodules.
- Output format (TSV-like with fixed headers) is suitable for downstream reconciliation or spreadsheet ingestion.

## Risks / Edge Cases
- Fails if a submodule path from `.gitmodules` is missing/uninitialized (`git ls-files` in that cwd will error).
- Heuristic classification may mislabel unusual text/binary formats.
- Uses `path.suffix` (case-sensitive compare) for code detection; uppercase variants may be undercounted as code.
- Treats all lines equally; no comment/blank filtering and no logical SLOC semantics.
- `latin-1` fallback in `is_text` can classify arbitrary bytes as text, potentially inflating text counts.

## Study Notes
- Design favors deterministic, low-overhead physical line counting over language-aware parsing.
- Binary exclusions are policy-driven and aligned with the docstring’s reference to `Docs/binary-proprietary-policy.md`.
