# Research: sources/base-system/lvm2/test/lib/flavour-ndev-cluster-lvmpolld.sh

Source group: `group-003864-b00b6d134244`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/test/lib/aux_t.sh`
- Purpose: Core test helper library for environment setup/teardown, daemon lifecycle, DM device construction, fault injection, and capability gating used by shell tests.
- Key symbols/config: `prepare_*`/`teardown_*` families, `generate_config`/`lvmconf`, device mutators (`delay_dev`, `error_dev`, `dropwrites_dev`, `zero_dev`), feature probes (`target_at_least`, `have_*`), env-driven switches like `LVM_TEST_LVMLOCKD`, `LVM_TEST_LOCK_TYPE_*`, `LVM_TEST_DEVICES_FILE`.
- Dependencies: `lib/utils`; heavy use of `dmsetup`, `lvm*`, `lvmlockd`, `lvmpolld`, `dmeventd`, `mdadm`, `losetup`, `wipefs`, `blkdiscard`, `systemctl`, `udevadm`, `python3/dbus` for `lvmdbusd`.
- Integration role: Operational backbone called by `inittest.sh` and individual tests to provision isolated test storage and restore system state.
- Risks: Writes `/etc/{corosync,dlm,sanlock}` and starts/stops system daemons; forceful process killing and dm removal can affect host if run outside isolated CI; many race-prone loops around udev/socket/process state.
- Study notes: Central place for lock-manager matrix behavior and cleanup guarantees; understanding `prepare_devs` + `teardown` explains most test side effects.

### `sources/base-system/lvm2/test/lib/brick-shelltest.h`
- Purpose: C++ shell-test runner framework with journaling, per-test timeout control, log multiplexing, kernel log capture, and resumable runs.
- Key symbols/config: `TEST_SUITE_TIMEOUT`, `TEST_TIMEOUT`, `Journal`, `TestCase`, `Main`, `Options`, `TimedBuffer`, `KMsg`, `run(argc,argv,fl_envvar)`.
- Dependencies: POSIX process/signal/select APIs, `bash` execution, filesystem access, optional `/dev/kmsg`/`klogctl`, `configure.h` feature macros.
- Integration role: Provides modern runner used by `runner.cpp`; replaces/extends legacy harness behavior.
- Risks: Signal-heavy process-group control can kill wrong processes if PID/PGID assumptions fail; kmsg access privilege differences; argument parser doesn’t support `--opt=value` in `Args::opt`.
- Study notes: `Journal` persistence (`journal` + `list`) is key for `--continue`; `Observer` marks `TEST WARNING` and upgrades pass to warned.

### `sources/base-system/lvm2/test/lib/check.sh`
- Purpose: Assertion wrapper library for verifying PV/VG/LV state and mapping topology in shell tests.
- Key symbols/config: `mirror_*`, `linear`, `active`/`inactive`, `in_sync`, `*_field`, `lv_on`/`lv_tree_on`, `raid_leg_status`, `compare_*`.
- Dependencies: `lvs/vgs/pvs`, `dmsetup`, and the `get` helper script functions.
- Integration role: Declarative validation layer used by tests after actions performed via aux helpers.
- Risks: Parsing command output/attribute strings is format-sensitive; some assertions rely on transient dm status that can race.
- Study notes: `in_sync` handles mirror/raid targets differently; `die` clears `debug.log`, which can hide context if reused incorrectly.

### `sources/base-system/lvm2/test/lib/dmsecuretest.c`
- Purpose: Security test utility to validate that secure DM table loading does not leave crypto key material in userspace memory.
- Key symbols/config: `rot13` obfuscated key, `dm_task_secure_data`, `dm_task_add_target("crypt", ...)`, optional `SLEEP` vs `SIGABRT`.
- Dependencies: libdevmapper API, root privileges, DM device availability.
- Integration role: Standalone verification aid invoked by tests/manual checks around secure table handling.
- Risks: Uses real DM create path; if run on wrong device/name may alter host DM namespace.
- Study notes: Explicit memory zeroing + compiler barriers are the core test mechanism.

### `sources/base-system/lvm2/test/lib/flavour-ndev-cluster-lvmpolld.sh`
- Purpose: Flavor preset for non-udev tests with clustered locking and lvmpolld.
- Key symbols/config: `LVM_TEST_LOCKING=3`, `LVM_TEST_LVMPOLLD=1`.
- Dependencies: Loaded by `inittest.sh`.
- Integration role: Selects behavior matrix for test run.
- Risks: Requires cluster-capable environment assumptions.
- Study notes: Minimal env overlay, no device dir override.

### `sources/base-system/lvm2/test/lib/flavour-ndev-cluster.sh`
- Purpose: Non-udev clustered flavor baseline.
- Key symbols/config: `LVM_TEST_LOCKING=3`.
- Dependencies: `inittest.sh`.
- Integration role: Cluster locking mode without lvmpolld toggle.
- Risks: Same cluster prerequisites.
- Study notes: Smallest clustered non-udev profile.

### `sources/base-system/lvm2/test/lib/flavour-ndev-devicesfile.sh`
- Purpose: Non-udev flavor enabling devices file workflow.
- Key symbols/config: `LVM_TEST_LOCKING=1`, `LVM_TEST_DEVICES_FILE=1`.
- Dependencies: `lvmdevices` support in tested build.
- Integration role: Drives tests through devicesfile path instead of filter-only discovery.
- Risks: Tests may fail on older builds without devices file feature.
- Study notes: Useful for coverage of `lvmdevices` add/del code paths.

### `sources/base-system/lvm2/test/lib/flavour-ndev-lvmpolld.sh`
- Purpose: Non-udev flavor with lvmpolld enabled.
- Key symbols/config: `LVM_TEST_LOCKING=1`, `LVM_TEST_LVMPOLLD=1`.
- Dependencies: `lvmpolld` binary/socket.
- Integration role: Exercises polling daemon interactions.
- Risks: daemon startup/cleanup races.
- Study notes: Common for async activation/pvmove polling tests.

### `sources/base-system/lvm2/test/lib/flavour-ndev-vanilla-extended.sh`
- Purpose: Non-udev vanilla plus opt-in extended tests.
- Key symbols/config: `LVM_TEST_LOCKING=1`, `LVM_TEST_EXTENDED=1`.
- Dependencies: Extended-only tests check this flag.
- Integration role: Gate for expensive/longer scenarios.
- Risks: runtime expansion; potential CI timeout pressure.
- Study notes: Works with `--with-extended` checks in `inittest.sh`.

### `sources/base-system/lvm2/test/lib/flavour-ndev-vanilla.sh`
- Purpose: Default non-udev vanilla profile.
- Key symbols/config: `LVM_TEST_LOCKING=1`.
- Dependencies: `inittest.sh`.
- Integration role: Baseline flavor.
- Risks: None beyond normal test assumptions.
- Study notes: Referenced as default in runner (`ndev-vanilla`).

### `sources/base-system/lvm2/test/lib/flavour-udev-cluster-lvmpolld.sh`
- Purpose: Udev-backed clustered flavor with lvmpolld.
- Key symbols/config: `LVM_TEST_LOCKING=3`, `LVM_TEST_LVMPOLLD=1`, `LVM_TEST_DEVDIR=/dev`.
- Dependencies: Real udev stack.
- Integration role: Runs tests against host `/dev` integration path.
- Risks: Higher host coupling than ndev flavors.
- Study notes: Exercises udev sync/settle behavior.

### `sources/base-system/lvm2/test/lib/flavour-udev-cluster.sh`
- Purpose: Udev-backed clustered flavor baseline.
- Key symbols/config: `LVM_TEST_LOCKING=3`, `LVM_TEST_DEVDIR=/dev`.
- Dependencies: cluster + udev environment.
- Integration role: Cluster tests with real device directory.
- Risks: system-level interactions.
- Study notes: No lvmpolld enablement.

### `sources/base-system/lvm2/test/lib/flavour-udev-lvmlockd-dlm.sh`
- Purpose: Udev flavor for lvmlockd + DLM lock manager.
- Key symbols/config: `LVM_TEST_LVMLOCKD=1`, `LVM_TEST_LVMLOCKD_TEST=1`, `LVM_TEST_LOCK_TYPE_DLM=1`, `LVM_TEST_LVMPOLLD=1`, `LVM_TEST_DEVDIR=/dev`.
- Dependencies: `lvmlockd`, `dlm`, `corosync`.
- Integration role: Enables DLM-backed shared VG test paths.
- Risks: real cluster daemon dependencies and host config mutation.
- Study notes: Test mode flag suggests per-test lvmlockd lifecycle handling.

### `sources/base-system/lvm2/test/lib/flavour-udev-lvmlockd-idm.sh`
- Purpose: Udev flavor for lvmlockd + IDM locking.
- Key symbols/config: `LVM_TEST_LOCK_TYPE_IDM=1` with `LVM_TEST_LVMLOCKD=1`, `LVM_TEST_LVMPOLLD=1`.
- Dependencies: IDM tooling (`seagate_ilm`, SG utils path in aux).
- Integration role: Covers IDM integration path.
- Risks: niche hardware/software prerequisites; fragile outside dedicated env.
- Study notes: Pairs with IDM-specific cleanup/injection helpers.

### `sources/base-system/lvm2/test/lib/flavour-udev-lvmlockd-sanlock.sh`
- Purpose: Udev flavor for lvmlockd + sanlock.
- Key symbols/config: `LVM_TEST_LOCK_TYPE_SANLOCK=1`, `LVM_TEST_LVMLOCKD=1`, `LVM_TEST_LVMPOLLD=1`, `LVM_TEST_DEVDIR=/dev`.
- Dependencies: `sanlock` service.
- Integration role: Shared-locking tests with sanlock backend.
- Risks: service startup and persistent host state interactions.
- Study notes: Aux adds host_id config when this is enabled.

### `sources/base-system/lvm2/test/lib/flavour-udev-lvmlockd-test.sh`
- Purpose: Udev lvmlockd test mode flavor, currently wired to DLM for `--test`.
- Key symbols/config: `LVM_TEST_LVMLOCKD_TEST=1`, `LVM_TEST_LVMLOCKD_TEST_DLM=1`, plus lvmpolld/lvmlockd enablement.
- Dependencies: lvmlockd test mode compatibility.
- Integration role: Special test harness path (not normal production lock manager flow).
- Risks: FIXME notes missing sanlock test-mode combination.
- Study notes: Intended for `check_lvmlockd_test` style runs.

### `sources/base-system/lvm2/test/lib/flavour-udev-lvmpolld.sh`
- Purpose: Udev vanilla with lvmpolld.
- Key symbols/config: `LVM_TEST_LOCKING=1`, `LVM_TEST_LVMPOLLD=1`, `LVM_TEST_DEVDIR=/dev`.
- Dependencies: lvmpolld + udev.
- Integration role: async polling with real `/dev`.
- Risks: daemon cleanup races.
- Study notes: Common operational flavor for poll daemon cases.

### `sources/base-system/lvm2/test/lib/flavour-udev-vanilla.sh`
- Purpose: Baseline udev flavor.
- Key symbols/config: `LVM_TEST_LOCKING=1`, `LVM_TEST_DEVDIR=/dev`.
- Dependencies: udev.
- Integration role: baseline when testing installed-stack behavior.
- Risks: less isolation than ndev mode.
- Study notes: simplest real-/dev profile.

### `sources/base-system/lvm2/test/lib/gen_data_blocks.c`
- Purpose: Test data generator/verifier for block streams and file sets, modeling dedupe/compression patterns and verifying persisted content integrity.
- Key symbols/config: `DeviceSlice`, `DataStream`/`BlockStream`, `TAG_SIZE`, `DEDUPE_MODULUS`, actions (`writeSlice`, `verifySlice`, `writeFiles`, `verifyFiles`), CLI `--data tag,dedupe,compress`.
- Dependencies: POSIX file I/O (`open/read/write/lseek/fsync`), `getopt_long_only`, aligned allocation (`posix_memalign`), `container_of`.
- Integration role: reusable workload tool for storage feature tests (e.g., VDO/dedupe/compression correctness).
- Risks: direct/raw I/O flags (`O_DIRECT`, `O_SYNC`) impose alignment/device constraints; destructive writes to target paths.
- Study notes: Verification can accept multiple streams (plus optional zero stream) and attributes blocks to stream by fixed 8-byte tag.

### `sources/base-system/lvm2/test/lib/get.sh`
- Purpose: Query helper library to normalize and extract PV/VG/LV fields and derived device trees for tests.
- Key symbols/config: `pv_field`, `vg_field`, `lv_field`, `lv_devices`, `lv_tree_devices`, `trim_`.
- Dependencies: `pvs/vgs/lvs`, shell text processing.
- Integration role: data access layer used by `check.sh` and test scripts.
- Risks: output format assumptions from lvm commands; recursive `lv_tree_devices_` logic tied to known segment types.
- Study notes: trims whitespace deterministically and disables valgrind/log epoch vars before command dispatch.

### `sources/base-system/lvm2/test/lib/harness.c`
- Purpose: Legacy C test harness that runs shell tests, captures output/kmsg, enforces output/time limits, and writes summary list/statuses.
- Key symbols/config: `MAX_LOG_SIZE`, `WRITE_TIMEOUT`, status enum/stats, `run()`, `drain()`, substitution of `@TESTDIR`/`@PREFIX`, env flags `VERBOSE/INTERACTIVE/QUIET`.
- Dependencies: fork/exec/wait/select/socketpair, optional `/dev/kmsg` or `klogctl`, filesystem for result logs.
- Integration role: older runner path parallel to newer brick runner.
- Risks: complex timeout/fullbuffer kill logic; uses host sysrq on timeout path; large in-memory read buffer growth if unlimited.
- Study notes: recognizes “TEST EXPECT FAIL” and “TEST WARNING” markers from helper tools.

### `sources/base-system/lvm2/test/lib/idm_inject_failure.c`
- Purpose: Small utility to inject failure rate into Seagate ILM/IDM service for fault-injection tests.
- Key symbols/config: `ilm_connect`, `ilm_inject_fault`, `ilm_disconnect`, CLI `<percent>`.
- Dependencies: `ilm.h`/ILM client library and running IDM service.
- Integration role: external trigger used in IDM-focused test scenarios.
- Risks: despite parameterized input, success message hardcodes `(100)`; behavior depends on external daemon state.
- Study notes: exits non-zero immediately on any ILM call failure; straightforward orchestration helper.

### `sources/base-system/lvm2/test/lib/inittest.sh`
- Purpose: Per-test bootstrap script: parses skip/require flags, loads flavour, creates isolated test dir, configures environment, traps teardown, starts optional daemons.
- Key symbols/config: `initskip`, `LVM_TEST_*` matrix, flavour sourcing (`lib/flavour-*`), `TESTDIR/PREFIX`, traps to `aux teardown`, root/dm conflict checks.
- Dependencies: `lib/utils`, `aux` wrapper, `dmsetup`, filesystem/device node operations, optional daemon start helpers.
- Integration role: mandatory prologue for shell tests; establishes consistent, isolated execution context.
- Risks: root-required flows can touch host `/dev` and daemons when udev flavors are used; strict mode (`set -euE -o pipefail`) can surface latent script fragility.
- Study notes: emits `@TESTDIR`/`@PREFIX` markers consumed by harness log substitution.

### `sources/base-system/lvm2/test/lib/lvm-wrapper.sh`
- Purpose: Wrapper that dispatches to built or installed `lvm`, with optional `gdb`, `valgrind`, or `strace` instrumentation.
- Key symbols/config: `CMD=${0##*/}`, `LVM_GDB`, `LVM_VALGRIND`, `LVM_STRACE`, `LVM_DEBUG_LEVEL` filtering.
- Dependencies: `lib/paths`, toolchain (`gdb/valgrind/strace`), built tree binaries.
- Integration role: ensures tests invoke intended lvm binary and debugging mode consistently.
- Risks: debug instrumentation can perturb timing/behavior; PATH stripping for installed mode may hide unintended binaries.
- Study notes: command name symlink pattern lets one wrapper serve `lvm`, `lvs`, `pvs`, etc.

### `sources/base-system/lvm2/test/lib/lvm_vdo_wrapper.sh`
- Purpose: Compatibility wrapper emulating deprecated `vdo` manager commands (`create/stop/remove/convert/printConfigFile`) for tests.
- Key symbols/config: `vdo_create_`, `vdo_stop_`, `vdo_remove_`, `vdo_convert_`; tools `oldvdoformat` and `oldvdoprepareforlvm`; YAML conf generation.
- Dependencies: `dmsetup`, `uuidgen`, `blockdev`, `udevadm`, awk; external legacy VDO formatting/prep binaries.
- Integration role: lets LVM VDO tests run on systems lacking native `vdo` CLI.
- Risks: “naive emulation” gaps vs real tool semantics; command parsing is permissive and may silently ignore options.
- Study notes: computes dm-vdo table params from CLI options and writes machine-generated conf in temp path.

### `sources/base-system/lvm2/test/lib/mke2fs.conf`
- Purpose: Deterministic mke2fs profile for tests to avoid host-default variability.
- Key symbols/config: `[defaults]` plus `[fs_types]` entries (`ext3`, `ext4`, `small`, `largefile`, etc.).
- Dependencies: consumed by `mke2fs`/`mkfs.ext*` when pointed to this config.
- Integration role: stabilizes filesystem creation behavior in test cases.
- Risks: divergence from distro defaults may hide real-world config interactions.
- Study notes: emphasizes fixed inode/block settings and enables common ext features.

### `sources/base-system/lvm2/test/lib/not.c`
- Purpose: Command inverter/expectation helper for shell tests (`not`, `should`, `invalid`, `fail` semantics).
- Key symbols/config: `_finished`, env `LVM_EXPECTED_EXIT_STATUS`, debug-log dump on `should` failures.
- Dependencies: fork/exec/wait, shell utilities for log listing/printing.
- Integration role: used in scripts to assert failure/specific exit codes without verbose boilerplate.
- Risks: `system()` usage for log printing/removal; behavior relies on argv[0] invocation name.
- Study notes: `should` always returns success but emits warning and debug logs when command failed.

### `sources/base-system/lvm2/test/lib/runner.cpp`
- Purpose: Minimal executable entrypoint for brick-based runner.
- Key symbols/config: `brick::shelltest::run(argc, argv, "LVM_TEST_FLAVOUR")`.
- Dependencies: `brick-shelltest.h`, C++ exceptions/iostream.
- Integration role: concrete binary used to launch tests with flavour envvar binding.
- Risks: only top-level exception reporting; otherwise delegates all behavior.
- Study notes: thin glue layer, no custom policy beyond envvar name.

### `sources/base-system/lvm2/test/lib/test-corosync-conf`
- Purpose: Template corosync config used by tests.
- Key symbols/config: marker comment, `@LOCAL_NODE@` placeholder, localhost multicast settings, quorum/logging stanzas.
- Dependencies: consumed by `aux create_corosync_conf`.
- Integration role: ephemeral cluster stack bootstrapping for DLM tests.
- Risks: writes into `/etc/corosync/corosync.conf`; network/multicast assumptions.
- Study notes: intentionally single-node-like setup (`expected_votes: 1`).

### `sources/base-system/lvm2/test/lib/test-dlm-conf`
- Purpose: Minimal DLM config template for tests.
- Key symbols/config: marker comment, `log_debug=1`, `enable_fencing=0`.
- Dependencies: copied by `aux create_dlm_conf`.
- Integration role: companion config for cluster lock tests.
- Risks: disables fencing, suitable only for test environments.
- Study notes: simple file, meant for quick service bootstrap.

### `sources/base-system/lvm2/test/lib/test-sanlock-conf`
- Purpose: Minimal sanlock config template for tests.
- Key symbols/config: marker comment, `use_watchdog=0`.
- Dependencies: copied by `aux create_sanlock_conf`.
- Integration role: sanlock startup in lvmlockd/sanlock tests.
- Risks: watchdog disabled, not production-safe defaults.
- Study notes: deliberately minimal to reduce external requirements.

### `sources/base-system/lvm2/test/lib/utils.sh`
- Purpose: Shared utility library for error handling, temp-dir creation, stacktrace/debug dump, udev transaction helpers, and test variable setup.
- Key symbols/config: `die`, `mkdtemp`, `STACKTRACE`, `skip`, `prepare_test_vars`, `init_udev_transaction`/`finish_udev_transaction`.
- Dependencies: shell tools (`dmsetup`, `gdb`, `find`, `udevadm`, etc.), optional `lib/paths`.
- Integration role: foundational support sourced by init/aux/check/get scripts across the suite.
- Risks: `STACKTRACE` performs extensive host introspection and may be heavy; cleanup/debug flows depend on many external tools being present.
- Study notes: defines PATH/LD_LIBRARY_PATH wiring to prefer build-tree binaries in non-installed runs.

