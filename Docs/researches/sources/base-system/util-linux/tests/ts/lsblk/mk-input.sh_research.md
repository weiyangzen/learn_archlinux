# Research: sources/base-system/util-linux/tests/ts/lsblk/mk-input.sh

Source group: `group-009459-d90807a46887`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/lsblk/README`
- Purpose: contributor workflow note for adding new `lsblk` regression fixtures/tests.
- Important symbols/configuration: expects a `<testname>` fixture tarball (`<testname>.tar.xz`), `.cols`-driven subtests, and expected outputs under `tests/expected/lsblk/`.
- Dependencies/tools: `mk-input.sh`, `./tests/run.sh lsblk`, git staging of both dump and expected files.
- Integration role: defines the contract between fixture capture (`tests/ts/lsblk/dumps`) and canonical assertions (`tests/expected/lsblk`), clarifying that tarball outputs are seed data, not authoritative expected results.
- Risks: if contributors rely directly on `lsblk-*` inside tarball, formatting drift across versions can cause brittle or misleading baselines.
- Study notes: key design choice is separation of captured environment data vs maintained expected output snapshots.

### `sources/base-system/util-linux/tests/ts/lsblk/lsblk`
- Purpose: test runner that replays each dump tarball through `lsblk --sysroot` and executes subtests based on `*.cols` files.
- Important symbols/configuration:
  - `TS_TOPDIR`, `functions.sh`, `ts_init/ts_finalize`, `ts_init_subtest/ts_finalize_subtest`.
  - `TS_CMD_LSBLK` command gate via `ts_check_test_command`.
  - Dump discovery: `find "$TS_SELF"/dumps -name "*.tar.xz" | sort`.
  - Per-subtest columns read from `.cols`, output/error appended to `${TS_OUTPUT}` and `TS_ERRLOG`.
- Dependencies: bash test harness helpers, `xz`, `tar`, `find`, and an available `lsblk` binary.
- Integration role: bridges stored environment snapshots and the generic util-linux test framework; `.cols` files define test matrix without changing runner logic.
- Risks:
  - Unquoted expansions in several places (`basename $dump`, `mkdir -p $dumpdir`, etc.) can break on unusual paths.
  - Runner assumes dump extraction layout (`$dumpdir/$name`) matches fixture structure.
  - Appending output (`>>`) requires harness isolation per subtest to avoid cross-test contamination.
- Study notes: comments explicitly codify policy: expected outputs are maintained externally (not from tarball) to absorb formatting evolution.

### `sources/base-system/util-linux/tests/ts/lsblk/mk-input.sh`
- Purpose: snapshot relevant `/proc`, `/sys`, udev, and `lsblk` outputs into a portable tarball fixture for regression testing.
- Important symbols/configuration:
  - Inputs: required `<testname>` argument; outputs `${TS_DUMP}.tar.xz`.
  - Command override: `TS_CMD_LSBLK=${TS_CMD_LSBLK:-"lsblk"}`.
  - Captures:
    - `/proc/self/mountinfo`, `/proc/swaps`, `/proc/version`.
    - `/sys/block`, `/sys/dev/block`, plus recursively discovered device attributes/symlinks.
    - Multi-device FS metadata for `btrfs` and `bcachefs`.
    - Per-device `udevadm info` plus synthetic `OWNER/GROUP/MODE` from `lsblk`.
  - `mk_output` writes `<subname>.cols` and corresponding `lsblk-...` sample outputs.
  - Locale pinned to POSIX (`LANG/LC_ALL/...`) for deterministic textual output.
- Dependencies: `bash`, `cp`, `find`, `readlink`, `lsblk`, `udevadm`, `tar` with xz support.
- Integration role: fixture producer for the `tests/ts/lsblk/lsblk` runner; generates both environment snapshot and column definitions that drive subtests.
- Risks:
  - Heavy dependence on host kernel/sysfs/udev state makes captures environment-specific.
  - Broad use of unquoted variable expansions may fail on edge-case paths.
  - Requires permissions/readability across many sysfs nodes; partial captures can silently degrade fidelity (`2>/dev/null` in many copies).
  - Uses plain `lsblk` once (`DEVS=$(lsblk ...)`) instead of `$TS_CMD_LSBLK`, which may reduce override consistency.
- Study notes: this script is intentionally a data-harvester; canonical assertions are later curated in `tests/expected/lsblk` per README policy.

