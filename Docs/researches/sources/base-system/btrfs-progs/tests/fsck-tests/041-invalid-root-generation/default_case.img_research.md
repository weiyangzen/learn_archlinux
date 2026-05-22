# Research: sources/base-system/btrfs-progs/tests/fsck-tests/041-invalid-root-generation/default_case.img

## Purpose
Binary fixture image for fsck test case `041-invalid-root-generation`. It represents a crafted filesystem state used to validate checker/repair behavior around invalid root generation metadata.

## Important Symbols / Config
- Fixture name follows harness convention: `default_case.img`.
- Size: `3072` bytes (`3 KiB`), indicating a compact synthetic artifact rather than a full filesystem dump.
- Binary fingerprint:
  - SHA-256: `0e50908c67ec632f45b7a28fbd52e33306ee4ecd634d610e66b92aabf33c5f6f`
  - `file(1)`: generic `data`
- Byte-level observation:
  - 192 lines in `xxd -g 1` dump (entire file examined).
  - Starts with non-text header-like bytes (`8b 66 95 72 ...`).
  - Contains long zero-filled regions and compressed/high-entropy segment beginning around offset `0x400` (prefix `78 da ...`).

## Dependencies
- Consumed by fsck test driver in `tests/fsck-tests` suite.
- Semantics coupled with case directory name `041-invalid-root-generation` and corresponding harness expectations.
- Operational interaction with `.lowmem_repairable` marker in same directory when lowmem+repair overrides are enabled.

## Integration Role
Acts as deterministic input payload for regression coverage. The test infrastructure uses this fixture to reproduce a known invalid-root-generation corruption scenario and verify tool response consistency.

## Risks
- Binary fixtures are opaque and hard to audit; accidental regeneration can silently change covered edge conditions.
- Small-size handcrafted images can be brittle across parser/checker changes if assumptions about structure evolve.
- Without nearby procedural reconstruction script, provenance is mostly by filename/history and hash.

## Study Notes
- Path-local context: directory contains only this image plus `.lowmem_repairable`, signaling a fixture-driven test case.
- Manifest metadata confirmed: size `3072`, mode `-rw-r--r--`, mtime `2026-05-22 12:21:01 +0800`.
- Recommended maintenance practice: track hash changes explicitly in commit review to preserve scenario integrity.
