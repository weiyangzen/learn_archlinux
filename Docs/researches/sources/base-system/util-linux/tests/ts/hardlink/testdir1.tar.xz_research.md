# Research: sources/base-system/util-linux/tests/ts/hardlink/testdir1.tar.xz

Source group: `group-009436-04777f66ea7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/hardlink/options`

### Purpose
Bash test driver for `hardlink` option behavior in util-linux’s `ts` test framework. It sets up a fixed fixture tree, runs multiple option-focused subtests, and emits normalized output for stable comparisons.

### Important symbols / configuration
- `TS_TOPDIR`, `TS_DESC="options"`: framework wiring.
- `. "$TS_TOPDIR"/functions.sh`: imports test harness helpers (`ts_init`, `ts_init_subtest`, `ts_finalize_*`, checks).
- `SRCDIR="$TS_OUTDIR/testdir1"`: extracted fixture location.
- `create_srcdir()`: deletes and re-extracts `testdir1.tar.xz` before tests needing clean state.
- `show_srcdir()`: canonical snapshot via `find ... -printf "%P\t%n\t%s\t%Ts\t%m\n" | sort`.
- `summary_clean()`: redacts volatile `hardlink` summary fields in `$TS_OUTPUT` (`Duration`, `Method`, compared-file counts/xattrs).

### Dependencies
- Required commands: `$TS_CMD_HARDLINK`, `xz`, `tar`, `wc`, plus `find`, `sed`, shell utilities.
- Assumes GNU-style `find -printf` and `tar -xJf`.

### Integration role
Covers these subtests:
- `orig`: baseline fixture listing.
- `dryrun`: verify `--dry-run` does not mutate links.
- `nargs`: multi-argument path/glob behavior.
- `noregex` or `regex-escapes`: conditional path based on `--exclude` regex support; includes escape-heavy pattern.
- `content`: `--content` mode; postprocessed due to nondeterministic winner metadata.
- `maximum-size-8191` / `maximum-size-8192`: boundary behavior around fixture file size.
Outputs are designed for harness diffing across runs/builds.

### Risks
- Known nondeterminism in `--content` winner metadata (explicit TODO in file).
- Coverage split (`noregex` vs `regex-escapes`) depends on build/runtime regex support, so behavior validated differs by environment.
- Portability risk outside GNU userland (`find -printf`, `tar -J`).

### Study notes
- `maximum-size` checks are meaningful because fixture files are exactly 8192 bytes.
- The script intentionally re-creates fixture before boundary tests to avoid cross-subtest mutation.

---

## `sources/base-system/util-linux/tests/ts/hardlink/testdir1.tar.xz`

### Purpose
Compressed fixture archive used by the `hardlink/options` test to create a deterministic source tree for link-deduplication option tests.

### Important symbols / configuration
- Binary `.tar.xz` payload (not source code).
- Archive metadata (from listing): ~25.8 KiB compressed, ~260 KiB uncompressed, CRC64.
- Contains `testdir1/` with 33 entries total: 26 files + 7 directories.
- All regular files are 8192 bytes.
- Permission mix across files:
  - `rw-r--r--` (19 files)
  - `rw-r-----` (4 files)
  - `rw-------` (3 files)
- Includes a filename with regex metacharacters and `§`, used by regex escaping test path.

### Dependencies
Consumed by `tar -C "$TS_OUTDIR" -xJf ...` in the test script; depends on xz/tar support in test environment.

### Integration role
Provides controlled variation in directory placement, permissions, names, and likely duplicate-sized content patterns so `hardlink` options (`--exclude`, `--content`, `--maximum-size`) can be exercised reproducibly.

### Risks
- Opaque binary fixture: hard to review in code diffs without extraction/listing.
- Regenerating archive with different tool defaults (timestamps/owner/ordering) can alter test outputs.
- Non-ASCII/special-character filename may behave differently under unusual locale/toolchain setups.

### Study notes
- For analysis, inspect with `tar -tJvf` and extract locally; do not treat raw blob bytes as human-readable source.
- Boundary tests in `options` rely directly on this archive’s all-8192-byte file sizing.

