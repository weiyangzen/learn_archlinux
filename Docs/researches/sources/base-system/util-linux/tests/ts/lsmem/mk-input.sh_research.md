# Research: sources/base-system/util-linux/tests/ts/lsmem/mk-input.sh

Source group: `group-009469-9d8d97c33915`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/lsmem/lsmem`

**Purpose**
- Test driver for `lsmem(1)` regression coverage using archived `/sys` dumps (`*.tar.bz2`) and `--sysroot` mode.
- Exercises multiple output/splitting formats to detect behavioral/output regressions across realistic memory-topology snapshots.

**Important symbols/configuration**
- `TS_TOPDIR` + `functions.sh`: pulls in shared util-linux test harness helpers.
- `ts_init`, `ts_init_subtest`, `ts_finalize_subtest`, `ts_finalize`: lifecycle orchestration.
- `ts_check_test_command "$TS_CMD_LSMEM"`: verifies tested binary command is available via harness config.
- `LSCOLUMNS="RANGE,SIZE,STATE,REMOVABLE,BLOCK,NODE,ZONES"`: canonical column set reused across invocations.
- `do_lsmem()`:
  - Logs command banners to `${TS_OUTPUT}`.
  - Runs `${TS_CMD_LSMEM} ... --sysroot "${dumpdir}/${name}"`.
  - Appends stdout/stderr to harness-managed output/error logs.

**Dependencies**
- External tools: `tar`, `bzip2`, `find`, `sort`, shell utilities.
- Test harness environment variables/functions from `functions.sh` (`TS_SELF`, `TS_OUTDIR`, log paths, command vars).
- Input fixtures: `tests/ts/lsmem/dumps/*.tar.bz2`.

**Integration role**
- Acts as matrix-style regression executor for `lsmem` formatting modes:
  - `--split` combinations (`STATE`, `REMOVABLE`, `none`, full column list).
  - `--output` subsets/full.
  - `--all`, `--raw`, `--json`, `-o +ZONES`, `--output-all`, default output.
- One subtest per dump archive, enabling per-fixture isolation in reports.

**Risks**
- Uses unquoted expansions in a few places (`basename $dump`, some arg passing), which is usually safe for controlled fixture names but brittle for whitespace/special chars.
- `tar -jxf` assumes bzip2-capable tar behavior and fixture integrity; corrupted archives can fail the loop mid-run.
- Output expectations likely rely on stable column semantics; upstream `lsmem` format changes can cause broad test churn.

**Study notes**
- This script validates `lsmem` against synthetic sysroots rather than host `/sys`, improving reproducibility.
- To understand assertion logic, inspect harness comparison/golden-output handling in `functions.sh` and adjacent expected-output files.
- Column/split coverage here indicates key user-facing API surface for `lsmem` compatibility.

---

### FILE: `sources/base-system/util-linux/tests/ts/lsmem/mk-input.sh`

**Purpose**
- Fixture-generation helper: snapshots host `/sys/devices/system/memory` into a compressed archive for `lsmem` regression tests.

**Important symbols/configuration**
- `TS_NAME="$1"`: required test/dump base name.
- `CP="cp -r --parent"`: preserves source path hierarchy under dump root.
- Archive flow:
  - Create `${TS_DUMP}/sys/devices/system`.
  - Copy `/sys/devices/system/memory`.
  - `tar jcvf $TS_NAME.tar.bz2 $TS_DUMP`.
  - Remove temporary dump directory.

**Dependencies**
- Host Linux sysfs mounted at `/sys`.
- Tools: `cp`, `tar` with bzip2 support, `rm`, `mkdir`, `basename`.

**Integration role**
- Produces the `.tar.bz2` artifacts consumed by the `lsmem` test runner above.
- Enables capturing real machine memory-topology layouts as regression fixtures.

**Risks**
- Host-dependent data capture: generated fixtures vary by machine/kernel/hotplug state.
- Requires sufficient permissions/readability of sysfs paths.
- Unquoted variable expansions can break with unusual test names containing spaces/shell metacharacters.

**Study notes**
- Best used on representative systems to diversify fixture corpus.
- Since fixtures encode environment-specific topology, version/control metadata about source system can aid reproducibility and debugging.

