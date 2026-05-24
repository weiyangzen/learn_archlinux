# Research: sources/virtualization-containers/qemu/tests/migration-stress/guestperf-batch.py

Source group: `group-036864-50014d5e7c01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/migration-stress/guestperf-batch.py`
- Purpose: Thin CLI entrypoint for “batch comparison” mode of migration performance tooling.
- Important symbols/config: `BatchShell` from `guestperf.shell`; passes `sys.argv[1:]`; exit code is delegated via `sys.exit(shell.run(...))`.
- Dependencies: Python 3, internal `guestperf` package/module layout.
- Integration role: One of several sibling wrappers exposing different guestperf sub-workflows as separate commands.
- Risks: No local argument validation/error handling; failures are entirely deferred to `BatchShell`.
- Study notes: Real behavior is in `guestperf/shell.py` (batch command parsing, input/output formats, failure semantics).

### `sources/virtualization-containers/qemu/tests/migration-stress/guestperf-plot.py`
- Purpose: Thin CLI entrypoint for graph plotting mode of migration test data.
- Important symbols/config: `PlotShell` from `guestperf.shell`; forwards argv; returns shell-provided status.
- Dependencies: Python 3, `guestperf.shell`.
- Integration role: Dedicated plotting command in the migration-stress toolchain.
- Risks: Wrapper-only script; usability and correctness depend on downstream plot implementation and available plotting libs there.
- Study notes: Inspect `PlotShell` for accepted result file format(s), graph backends, and non-interactive/CI behavior.

### `sources/virtualization-containers/qemu/tests/migration-stress/guestperf.py`
- Purpose: Main/direct invocation CLI for guest migration performance runs.
- Important symbols/config: `Shell` from `guestperf.shell`; executes `shell.run(argv)`.
- Dependencies: Python 3 + internal `guestperf` module.
- Integration role: Primary top-level command, likely orchestrating test execution and data capture used by batch/plot modes.
- Risks: Same wrapper pattern; all operational guarantees are external to this file.
- Study notes: Compare `Shell` vs `BatchShell`/`PlotShell` command surface to understand full workflow boundaries.

### `sources/virtualization-containers/qemu/tests/migration-stress/initrd-stress.sh`
- Purpose: Builds a tiny initrd containing the stress binary as `/init`.
- Important symbols/config: Args `INITRD` (output path) and `STRESS` (input executable); temporary directory via `mktemp`; `find | cpio -H newc | gzip -9`.
- Dependencies: POSIX shell, `mktemp`, `cpio`, `gzip`.
- Integration role: Build-time packaging step used by Meson `custom_target` to generate bootable stress initrd.
- Risks: Assumes required tools exist; no explicit error checking on `cp`, `cpio`, `gzip`; `mktemp -p ''` may be less portable across environments.
- Study notes: Confirm the guest boot path expects `/init` exactly and that output compression format matches VM launch expectations.

### `sources/virtualization-containers/qemu/tests/migration-stress/meson.build`
- Purpose: Defines build targets for stress workload binary and derived initrd image.
- Important symbols/config:
  - Optional deps: `sysprof-capture-4` and static `glib-2.0`.
  - `executable('stress', files('stress.c'), link_args: ['-static'], build_by_default: false)`.
  - `custom_target('initrd-stress.img', command: [initrd-stress.sh, @OUTPUT@, @INPUT@])`.
- Dependencies: Meson, pkg-config, toolchain capable of static linking, shell script from same dir.
- Integration role: Bridges C workload into test artifact consumable by migration stress tests.
- Risks: Static linking can fail on systems lacking static glib/libc pieces; optional deps imply feature/perf variation; non-default build means artifact may be missing unless explicitly requested.
- Study notes: Check where `initrd-stress.img` is referenced by test launch configs and whether fallback behavior exists when target is not built.

### `sources/virtualization-containers/qemu/tests/migration-stress/stress.c`
- Purpose: Guest-side memory/CPU stress program, designed to run either as normal process or PID 1 in minimal initrd; continuously dirties RAM to pressure migration.
- Important symbols/config:
  - CLI options: `--ramsize GB`, `--cpus N`; defaults `ramsizeGB=1`, CPUs from `_SC_NPROCESSORS_ONLN`.
  - PID 1 mode: mounts `/proc`, `/sys`, `/dev`; creates `/dev/urandom` and `/dev/random`; reads kernel cmdline (`ramsize=`).
  - Core workers: `stress()` spawns `ncpus-1` pthreads + main thread, each running `stressone(ramsizeMB_per_cpu)`.
  - Throughput logging: prints per-1GiB elapsed copy time.
- Dependencies: QEMU portability header `qemu/osdep.h`, glib alloc/string utils, pthreads, Linux-specific syscalls/APIs (`mount`, `mknod`, `reboot`, `/proc/cmdline`, `/dev/urandom`).
- Integration role: Main workload payload embedded in initrd and booted in guest during migration stress experiments.
- Risks:
  - Pointer math in `stressone()` increments pointer before dereference in the inner loop, which can cause boundary misalignment/possible overrun behavior at page edges.
  - `pthread_create()` return value is ignored; partial thread-start failures are silent.
  - No bounds checks on large `ramsizeGB`; memory allocation failure paths depend on glib abort semantics.
  - Linux/initrd assumptions are hard-coded (mount layout, device nodes, reboot behavior).
- Study notes:
  - Validate intended memory-touch pattern vs current XOR loop indexing.
  - Confirm whether cmdline parse ambiguity (`not present` vs `parsed success`) is acceptable for test harness defaults.
  - Trace how host-side migration scripts parse the INFO logs for metrics.

