# Research: sources/base-system/e2fsprogs/tests/f_dup_de/expect-nohtree.1

Source group: `group-001659-3d74cfc6f27a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_dup_de/expect-nohtree.1`
- **Purpose**: Golden output for the first `e2fsck` pass when testing duplicate directory entry repair on a filesystem where `dir_index`/htree support is disabled.
- **Important symbols/config**: Contains expected interactive repair prompts and answers (`Clear? yes`, `Rename ...? yes`), plus `INDEX_FL` warning handling.
- **Dependencies**: Tightly coupled to `e2fsck` message text, pass ordering, and to the test image contents.
- **Integration role**: Used by the test harness to assert that first run modifies filesystem and exits with status `1`.
- **Risks**: Very brittle against message wording changes, localization differences, or behavioral changes in duplicate-name conflict resolution.
- **Study notes**: Key behavior here is two-layer repair: clear duplicate entries, then resolve non-unique filename via rename suffix (`~0`).

### FILE: `sources/base-system/e2fsprogs/tests/f_dup_de/expect-nohtree.2`
- **Purpose**: Golden output for second `e2fsck` pass after repairs on non-htree variant.
- **Important symbols/config**: Clean 5-pass check, no repair prompts, `Exit status is 0`.
- **Dependencies**: Depends on prior successful first-pass repair and deterministic filesystem state.
- **Integration role**: Confirms idempotence/cleanliness after fix-up.
- **Risks**: False failures if upstream adds informational lines or reorders benign output.
- **Study notes**: The pair `.1/.2` encodes “repair then verify clean” semantics.

### FILE: `sources/base-system/e2fsprogs/tests/f_dup_de/expect.1`
- **Purpose**: Golden output for first `e2fsck` pass in normal (htree-capable) mode.
- **Important symbols/config**: Similar duplicate-entry handling as non-htree, but no `INDEX_FL`/htree-clearing warning.
- **Dependencies**: Bound to `e2fsck` textual output and image fixture.
- **Integration role**: Baseline expected repair transcript for default feature set.
- **Risks**: Prompt text or duplicate-handling policy changes can invalidate expected output.
- **Study notes**: Compare with `expect-nohtree.1` to isolate behavior introduced by disabling `dir_index`.

### FILE: `sources/base-system/e2fsprogs/tests/f_dup_de/expect.2`
- **Purpose**: Golden output for second clean-check pass in normal mode.
- **Important symbols/config**: Only standard pass banners + final usage stats + `Exit status is 0`.
- **Dependencies**: Requires first pass to have fully resolved duplicates.
- **Integration role**: Verifies no residual corruption after repair in default feature mode.
- **Risks**: Sensitive to cosmetic output drift.
- **Study notes**: Mirrors `expect-nohtree.2`; difference focus is first-pass behavior, not clean-pass behavior.

### FILE: `sources/base-system/e2fsprogs/tests/f_dup_de/image.gz`
- **Purpose**: Compressed filesystem image fixture containing crafted duplicate directory entry corruption.
- **Important symbols/config**: Gzip-compressed binary blob (`image`); consumed by test script and sometimes mutated (feature toggling).
- **Dependencies**: Requires `gunzip/gzip`, writable temp path, and tooling (`debugfs`, `e2fsck`) that understands the filesystem format.
- **Integration role**: Primary data source that drives all expected transcripts.
- **Risks**: Binary fixture opacity makes intent hard to audit; corruption or regeneration drift can silently desync expected logs.
- **Study notes**: Treat as canonical test corpus; behavioral understanding comes from script + expected outputs rather than direct reading.

### FILE: `sources/base-system/e2fsprogs/tests/f_dup_de/name`
- **Purpose**: Human-readable test title: `duplicate directory entries`.
- **Important symbols/config**: Single-line descriptor used by test framework reporting.
- **Dependencies**: Test harness conventions for reading `name`.
- **Integration role**: Improves diagnostics/log readability.
- **Risks**: Minimal; only reporting quality impact.
- **Study notes**: Confirms test intent at a glance.

### FILE: `sources/base-system/e2fsprogs/tests/f_dup_de/script`
- **Purpose**: Orchestrates setup and execution of the duplicate-directory-entry test, including no-htree variant handling.
- **Important symbols/config**:
  - Checks `DEBUGFS_EXE` executable availability; skips test if missing.
  - `HTREE` gate: when unset, decompresses fixture, runs `debugfs` command `feature ^dir_index`, recompresses, switches expected files to `expect-nohtree.*`.
  - Sources `. $cmd_dir/run_e2fsck` to execute core fsck test flow.
  - Cleans temp gzip (`rm -f "$TMPFILE".gz`).
- **Dependencies**: `debugfs`, `gunzip`, `gzip`, shell env vars (`DEBUGFS_EXE`, `HTREE`, `TMPFILE`, `test_dir`, `cmd_dir`), and shared harness script `run_e2fsck`.
- **Integration role**: Connects fixture + expected outputs + common runner; injects feature-flag variation without duplicating test logic.
- **Risks**:
  - Shell quoting style is mostly safe but still depends on externally set vars being sane.
  - In-place feature mutation could fail silently (`>/dev/null 2>&1`) and produce misleading diffs.
  - Behavioral split keyed on empty `HTREE` may be non-obvious to new contributors.
- **Study notes**: This is a pattern test: variant selection via environment, then delegation to shared `run_e2fsck` machinery.

