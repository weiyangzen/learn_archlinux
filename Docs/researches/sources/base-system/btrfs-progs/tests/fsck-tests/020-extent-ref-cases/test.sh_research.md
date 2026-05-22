# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/test.sh

## Purpose
Entry-point test driver for fsck extent-reference scenarios in this directory. It invokes `btrfs check` against all local `.img/.img.xz/.raw/.raw.xz` fixtures.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Dependency bootstrap: `source "$TEST_TOP/common" || exit`
- Prerequisite gate: `check_prereq btrfs`
- Local wrapper:
  - `check_image() { run_check "$TOP/btrfs" check "$1"; }`
- Execution fan-out:
  - `check_all_images`

## Dependencies
- `tests/common` provides `check_prereq`, `run_check`, `check_all_images`, `extract_image`.
- `check_all_images` discovers and sorts image fixtures, restoring `.img` via `btrfs-image -r` and decompressing `.xz` where needed.
- Runtime dependency on built `btrfs` binary at `$TOP/btrfs`.

## Integration Role
This script binds fixture corpus to a single fsck regression run. It is the orchestration layer; data fidelity lives in the accompanying binary fixtures.

## Risks
- `check_all_images` uses sorted `find`; adding/removing files changes run scope and order automatically.
- Failures may come from decompression/restore pipeline, not necessarily fsck correctness, so triage must inspect harness logs.

## Study Notes
- Inline comments document target cases: keyed/shared refs, no-inline/no-skinny refs, lowmem false-alert guard, and reloc-tree backrefs with self-pointing/short-lived characteristics.
- Current file hash (SHA-256): `8ca70d26cf30a13544fcb8a1b07a50701741b2f1a011004651e2584eb55c38e5`.
