# Research: sources/base-system/nftables/py/src/nftables.py

Source group: `group-004177-f0be556f7856`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/py/src/__init__.py`
- **Purpose:** Package surface re-export; exposes symbols from `nftables.py` at package import time.
- **Important symbols/configuration:** `from .nftables import *` (no local symbols, no `__all__` override here).
- **Dependencies:** Relative import of sibling module `nftables`.
- **Integration role:** Lets consumers do `import ...src` and access `Nftables`/`SchemaValidator` directly without importing submodule explicitly.
- **Risks:** Wildcard export can leak unintended names and make API changes in `nftables.py` automatically propagate.
- **Study notes:** API stability is effectively controlled by what `nftables.py` defines as public (names not prefixed with `_`).

## FILE: `sources/base-system/nftables/py/src/nftables.py`
- **Purpose:** Python `ctypes` wrapper around `libnftables` plus JSON-schema validation helper for nft JSON payloads.
- **Important symbols/configuration:**
  - `NFTABLES_VERSION = "0.1"`.
  - `SchemaValidator`: lazy loads `schema.json`, then uses `jsonschema.validate(...)`.
  - `Nftables`: owns native context (`self.__ctx`) and binds many `libnftables` C APIs (`nft_ctx_*`, `nft_run_cmd_*`).
  - Flag maps: `input_flags`, `debug_flags`, `output_flags` with conversion helpers `_flags_to_numeric` / `_flags_from_numeric`.
  - Command entrypoints: `cmd`, `json_cmd`, `cmd_from_file`; environment controls like include paths, vars, dry-run.
- **Dependencies:** Standard libs (`json`, `ctypes`, `os`), runtime dependency on `jsonschema`, and system shared object `libnftables.so.1` ABI.
- **Integration role:** Core Python binding layer for configuring nft context, executing rules/commands, and obtaining buffered stdout/stderr from libnftables.
- **Risks:**
  - Hard ABI coupling to shared library symbol set/version (`LoadLibrary` or symbol mismatch fails at runtime).
  - Minimal error handling around native library calls.
  - Type behavior in `cmd`/`cmd_from_file` depends on input type (bytes vs str), which can surprise callers.
  - `_flags_from_numeric` may return mixed types (string names plus raw int for unknown bits).
  - Resource cleanup relies on `__del__`, which is not deterministic in all Python lifecycle cases.
- **Study notes:** This is mostly a thin 1:1 binding, so upstream `libnftables` docs define semantics; this file mainly manages Python encoding/flag ergonomics and context state.

## FILE: `sources/base-system/nftables/py/src/schema.json`
- **Purpose:** Declares JSON structure expected by `json_validate`.
- **Important symbols/configuration:**
  - Root schema type `object`.
  - Requires property `"nftables"`.
  - `"nftables"` must be an `array` of `object` items.
  - Declares `$schema` as `http://json-schema.org/schema#`.
- **Dependencies:** Consumed by `SchemaValidator` in `nftables.py` via Python `jsonschema` package.
- **Integration role:** Optional preflight validation for JSON command payloads before passing to libnftables.
- **Risks:**
  - Uses `minitems` (lowercase `i`), which is likely a typo for JSON Schema keyword `minItems`; typo may be ignored by validators.
  - Schema is intentionally broad (items only typed as object), so it does not enforce nftables command-level shape/details.
- **Study notes:** Treat this as a lightweight envelope check, not a strict contract for full nftables JSON grammar.

