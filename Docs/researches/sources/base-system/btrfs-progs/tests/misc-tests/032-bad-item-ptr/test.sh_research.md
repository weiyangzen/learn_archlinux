# Research: sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/test.sh

## Purpose
Minimal misc regression test ensuring `btrfs inspect-internal dump-tree` does not segfault on a heavily corrupted tree leaf, while `btrfs check` still reports failure for that corruption (issue `#128`).

## Important Symbols / Flow
- `source "$TEST_TOP/common"`:
  Loads shared test harness functions and environment.
- `check_prereq btrfs`:
  Verifies `$TOP/btrfs` test binary exists before execution.
- Local override `check_image()`:
  - `run_check "$TOP/btrfs" inspect-internal dump-tree "$1"`
  - `run_mustfail "btrfs check failed to detect such corruption" "$TOP/btrfs" check "$1"`
- `check_all_images`:
  Enumerates and restores image fixtures in the directory (`*.raw.xz` included), then invokes `check_image` for each restored image.

## Dependencies
- Internal harness: `tests/common` functions `check_prereq`, `run_check`, `run_mustfail`, `check_all_images`, plus helper `extract_image`.
- Binaries/tools:
  - `$TOP/btrfs` (btrfs CLI from current build)
  - `xz` (indirectly via `check_all_images` path for `.raw.xz` fixtures)
- Data fixture in same directory: `bad_item_ptr.raw.xz`.

## Integration Role
- Sits in `tests/misc-tests/032-bad-item-ptr` as a focused scenario test.
- Uses harness convention of local `check_image` shadowing to customize validation logic for each extracted image.
- Participates in btrfs-progs regression suite as a crash-safety and corruption-detection guardrail.

## Risks / Caveats
- No explicit assertion on `dump-tree` output content; it validates non-crash behavior only via successful exit.
- `run_mustfail` accepts any non-zero exit for `btrfs check`; does not validate specific error text/classification.
- Behavior sensitivity to harness semantics: overriding `check_image` relies on stable call contract in `check_all_images`.

## Study Notes
- Test is intentionally concise (17 lines) and leans on harness abstractions for decompression, image iteration, logging, and pass/fail control.
- Good example of how btrfs-progs misc tests encode a specific historical bug with minimal scripting surface area.
