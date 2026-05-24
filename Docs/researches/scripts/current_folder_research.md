# Folder Research: scripts

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `scripts/clone-case-sensitive-sources.sh`

- Status: `OK`
- Shell helper to clone or fast-refresh a small set of upstream repositories that are known to have case-sensitivity friction on default macOS volumes. It supports a caller-provided destination root and falls back to `$...
- - `set -euo pipefail`: hard-fail mode for unset vars and command errors.

### `scripts/source_inventory.py`

- Status: `OK`
- Computes an approximate inventory of text and code lines for each git submodule in this repository. It is positioned as a study/estimation tool rather than strict SLOC accounting.
- - `ROOT = pathlib.Path(__file__).resolve().parents[1]`: repository root anchor.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
