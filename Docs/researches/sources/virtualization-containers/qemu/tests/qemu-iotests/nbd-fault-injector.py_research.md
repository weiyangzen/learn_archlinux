# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/nbd-fault-injector.py

Source group: `group-036884-fa7467a4cda7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/307`
- Purpose: Python iotest for QMP block export APIs, focused on NBD export lifecycle, permissions, iothread behavior, and deletion semantics.
- Important symbols/configuration: `script_initialize(... unsupported_fmts=['luks','vpc'], supported_platforms=['linux'])`; QMP commands `nbd-server-start`, `block-export-add/del`, `query-block-exports`; export options like `writable`, `writethrough`, `fixed_iothread`, `iothread` list.
- Dependencies: `iotests` helpers (`VM`, `QemuIoInteractive`, `qemu_nbd_list_log`), QEMU QMP server, local UNIX socket NBD.
- Integration role: Regression/spec test for export API contract and error handling, including in-use deletion and hard removal behavior.
- Risks: Timing sensitivity around device deletion/events; behavior tightly coupled to exact error strings/ordering; Linux-only.
- Study notes: Cross-check with block export implementation and iothread assignment rules; compare with generic export tests for overlap.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/307.out`
- Purpose: Golden output for test 307.
- Important symbols/configuration: Confirms expected `GenericError` messages, export list states, `BLOCK_EXPORT_DELETED` event, hard-delete causing client I/O error, and NBD multi-thread rejection.
- Dependencies: Output filtering normalizes timestamps and throughput.
- Integration role: Canonical behavior snapshot used by `check` diffing.
- Risks: Any QMP wording change can break test even if semantics are unchanged.
- Study notes: Useful map of intended negative-path behaviors for block-export QAPI.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/308`
- Purpose: Bash iotest for FUSE exports beyond generic coverage: mountpoint constraints, read-only/writable behavior, growth/shrink rules, regression for zero-unmap write, and multithreaded FUSE export.
- Important symbols/configuration: `fuse_export_add/del` helpers; `_supported_proto file`; `_require_disk_usage`; tests `growable`, `writable`, `iothread` list; uses `dd`, `fallocate`, `truncate`, `qemu-img compare/check`.
- Dependencies: `common.rc`, `common.filter`, `common.qemu`; Linux `/dev/urandom`; FUSE-enabled QEMU.
- Integration role: Deep behavioral verification of FUSE export semantics and prior bug regression (`issues/1507`).
- Risks: Host FS and capabilities (e.g. `CAP_DAC_OVERRIDE`) alter outcomes; mount/unmount timing can be flaky; environment-dependent FUSE config warnings.
- Study notes: High-value file for understanding protocol-node vs format-node export effects and growability semantics.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/308.out`
- Purpose: Reference output for FUSE export test.
- Important symbols/configuration: Verifies mountpoint validation errors, read-only chmod failures, duplicate mountpoint rejection, `BLOCK_EXPORT_DELETED` events, non-growable ENOSPC behavior, growable success, and multi-thread bench completion.
- Dependencies: Filtered placeholders (`TIMESTAMP`, `X.XXX`).
- Integration role: Ensures behavioral stability of FUSE export UX and QMP lifecycle.
- Risks: Sensitive to kernel/FUSE message variations and CLI text formatting changes.
- Study notes: Good quick checklist when debugging FUSE export regressions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/310`
- Purpose: Copy-on-read test with an explicit `bottom` node in a three-layer qcow2 chain.
- Important symbols/configuration: `blockdev-add` driver `copy-on-read`, `bottom='node2'`; chain layout base/mid/top with known patterns; `qemu-img rebase -u -b ''` to validate copied-up data.
- Dependencies: Python `iotests`, qcow2 backing support, QMP/HMP `human-monitor-command`.
- Integration role: Verifies COR propagation across nodes when bottom bound is present, not just simple overlays.
- Risks: Minimal logging means failures may be less diagnosable without reproducing locally.
- Study notes: Compare with test 216 mentioned in comments to understand variant coverage.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/310.out`
- Purpose: Expected minimal output for COR test.
- Important symbols/configuration: Only empty successful QMP returns and phase banners.
- Dependencies: Implies correctness is mostly validated by command exit status and pattern reads.
- Integration role: Confirms no unexpected QMP errors during COR and rebase path.
- Risks: Sparse output can hide partial behavior changes if command still exits 0.
- Study notes: Pair with script logic to understand implicit assertions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/312`
- Purpose: Tests `drive-mirror` behavior on `quorum` source, especially how zero-readable regions are represented and mirrored.
- Important symbols/configuration: quorum image-opts (`vote-threshold=2`, 3 children), crafted scenarios mixing unallocated/zero/data clusters, mirror job lifecycle (`drive-mirror`, `block-job-complete`), destination map inspection.
- Dependencies: qcow2, Linux, `quorum` driver availability, `common.qemu`.
- Integration role: Ensures block status flags (notably zero regions) are interpreted correctly by mirror to preserve sparse/efficient layout.
- Risks: Depends on exact cluster-level mapping behavior; fragile if quorum map heuristics change.
- Study notes: Map expectations in comments are highly instructive for block status semantics.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/312.out`
- Purpose: Golden output for quorum + mirror test.
- Important symbols/configuration: Final `qemu-img map` destination regions match intended data-only extents; job state transitions shown.
- Dependencies: Filtered timestamps and perf lines.
- Integration role: Confirms mirror result structure, not just byte-equivalence.
- Risks: Output may shift with map formatting changes.
- Study notes: Final map lines are the core acceptance criteria.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/313`
- Purpose: Regression test for commit `c8bf9a9169`, stressing qcow2 refcount cache/refcount block interactions during commit.
- Important symbols/configuration: explicit `cluster_size=4096`, `refcount_bits=64`, computed cluster counts to exceed cache (`ref_blocks=4`), overlay zeroing then `qemu-img commit`, `qemu-img check`.
- Dependencies: qcow2, Linux, file protocol.
- Integration role: Validates metadata correctness under refcount pressure and commit path.
- Risks: Math assumptions tie to qcow2 layout details; changing defaults may invalidate crafted sizes.
- Study notes: Good specimen for designing metadata stress tests via deterministic geometry calculations.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/313.out`
- Purpose: Expected output for regression test 313.
- Important symbols/configuration: Confirms full writes, successful commit, clean `qemu-img check`.
- Dependencies: size filtered as `SIZE`.
- Integration role: Baseline proving no corruption after stressed commit.
- Risks: Limited structural validation beyond `check`.
- Study notes: Image end offset can be useful for sanity when debugging allocation drift.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/314`
- Purpose: Tests `qemu-img rebase -c` (compressed rebase) across format compatibility and backing-chain transformations.
- Important symbols/configuration: size partitioning into half/third; cases for raw incompatibility, no-backing rebase, raw backing import, removing intermediate delta, unaligned partial-cluster merge.
- Dependencies: qcow2 + Linux, `qemu-img`, `qemu-io`.
- Integration role: Verifies data correctness and compression state after rebasing with compression.
- Risks: Compression ratio/reporting or cluster accounting changes can alter expected `check` stats.
- Study notes: Case 5 is important for boundary correctness on unaligned data during compressed rebase.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/314.out`
- Purpose: Reference output for compressed rebase cases.
- Important symbols/configuration: raw rejection message, read validations, `qemu-img check` compressed cluster percentages (often 100%).
- Dependencies: filtered perf/time fields.
- Integration role: Captures intended user-visible behavior of `rebase -c`.
- Risks: Error string exactness and check-report formatting stability.
- Study notes: Compare allocation percentages across cases to understand expected copy-up scope.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/Makefile`
- Purpose: Minimal clean target for generated test artifacts.
- Important symbols/configuration: `CLEANFILES=*.out.bad *.notrun check.log check.time*`.
- Dependencies: `make`, shell `rm`.
- Integration role: Lightweight cleanup helper in iotests dir.
- Risks: Does not clean many scratch artifacts; relies on test scripts for deeper cleanup.
- Study notes: Mostly legacy convenience; main orchestration is Python `check`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/README`
- Purpose: High-level intro and usage instructions.
- Important symbols/configuration: run `./check`, format flags like `-qcow2`.
- Dependencies: qemu, qemu-img, qemu-io binaries.
- Integration role: Entry documentation for test suite users.
- Risks: May lag behind newer options/features.
- Study notes: Good orientation; deeper behavior is in `check` and helper scripts.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/check`
- Purpose: Main Python test runner CLI for selecting and executing iotests.
- Important symbols/configuration: `make_argparser()`, format/protocol flags, groups/exclusion/start-from logic, `--` passthrough command mode, dry-run heuristics, `TestFinder` + `TestEnv` + `TestRunner`.
- Dependencies: local modules `findtests`, `testenv`, `testrunner`; Python argparse/pathlib/shutil.
- Integration role: Central orchestrator that creates env and runs selected tests in parallel jobs.
- Risks: Dry-run support-detection is heuristic text parsing; argument complexity can hide edge cases.
- Study notes: Key file for understanding how test metadata (`# group:`) becomes execution set.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/common.filter`
- Purpose: Canonical output normalization filters for reproducible diffs.
- Important symbols/configuration: `_filter_qemu_io`, `_filter_qmp`, `_filter_img_create`, `_filter_qemu_img_map`, `_filter_nbd`, path/imgfmt replacement helpers.
- Dependencies: GNU `sed` (`gsed`), shell utilities.
- Integration role: Stabilizes outputs across hosts/time/runtimes so `.out` references are maintainable.
- Risks: Over-filtering can mask real regressions; under-filtering causes flaky diffs.
- Study notes: Essential when adding tests; choose smallest filter set needed.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/common.nbd`
- Purpose: Shared helpers to start/stop `qemu-nbd` on UNIX/TCP with port probing.
- Important symbols/configuration: `nbd_server_start_unix_socket`, `nbd_server_start_tcp_socket`, PID/fifo management, port range `10809..10909`.
- Dependencies: `QEMU_NBD`, FIFOs, bash FD features.
- Integration role: Reusable infra for NBD-based tests.
- Risks: Port race windows; bash-version-specific FD behavior; startup stderr parsing dependence.
- Study notes: Useful pattern for robust daemon startup with diagnosable failures.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/common.pattern`
- Purpose: Helpers to generate patterned I/O workloads and allocation checks.
- Important symbols/configuration: `io_test`, `io_test2`, `is_allocated`, pattern derivation by offset.
- Dependencies: `$QEMU_IO`, `_filter_qemu_io`.
- Integration role: Reduces duplication in tests that need repeatable structured writes/reads.
- Risks: Assumes certain cluster/L2 geometry; easy to misuse if offsets/sizes mismatch format specifics.
- Study notes: Good reusable primitives for cluster-boundary stress.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/common.qemu`
- Purpose: Multi-instance QEMU launcher and monitor communication framework for bash tests.
- Important symbols/configuration: `_launch_qemu`, `_send_qemu_cmd`, `_timed_wait_for`, event capture/cache (`QEMU_EVENTS`), `_wait_event`, `_cleanup_qemu`.
- Dependencies: FIFO IPC, QMP/HMP, filter pipeline, bash arrays/fds.
- Integration role: Core control plane for most bash iotests involving QMP jobs/events.
- Risks: Timeout/race sensitivity; output/event interleaving complexity; heavy reliance on shell behavior.
- Study notes: Critical to understand event handling semantics when debugging flaky job/event tests.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/common.rc`
- Purpose: Global runtime setup and common utility/wrapper functions for bash tests.
- Important symbols/configuration: protocol/image path setup (`TEST_IMG` variants), tool wrappers with valgrind/gdb, `_make_test_img`, `_cleanup_test_img`, capability checks (`_supported_fmt`, `_require_drivers`, etc.).
- Dependencies: many env vars (`IMGFMT`, `IMGPROTO`, tool paths), qemu binaries, shell tools.
- Integration role: Foundation layer every bash iotest depends on for environment normalization.
- Risks: Very stateful globals; protocol-specific branches are complex and easy to regress.
- Study notes: Start here when a test passes standalone command but fails in harness.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/common.tls`
- Purpose: TLS test credential lifecycle helpers (x509 + PSK).
- Important symbols/configuration: fixed RSA key seed, `tls_x509_create_root_ca/server/client`, `tls_psk_create_creds`, cleanup utilities.
- Dependencies: `certtool`, `psktool`, filesystem under `${TEST_DIR}/tls`.
- Integration role: Enables deterministic TLS setup for tests without external PKI management.
- Risks: External tool availability/version differences; shared fixed key is test-only and not production-safe.
- Study notes: Handy reference for creating minimal cert chains with hostname/IP fields.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/fat16.py`
- Purpose: In-repo FAT16 implementation used to validate QEMU `vvfat` behavior.
- Important symbols/configuration: classes `MBR`, `FatBootSector`, `FatDirectoryEntry`, `Fat16`; constants `SECTOR_SIZE`, `DIRENTRY_SIZE`; FAT traversal/allocation and file ops (`truncate_file`, `write_file`, `create_file`).
- Dependencies: Python stdlib (`typing`, `string`); external sector reader/writer callbacks.
- Integration role: Deterministic model/utility layer for filesystem-level tests.
- Risks: Intentionally partial FAT16 support (ignores long file names, simplified metadata), heavy `assert`-based error handling.
- Study notes: Good for understanding on-disk layout math and cluster-chain manipulations.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/findtests.py`
- Purpose: Discovers tests and resolves selection logic by groups/names.
- Important symbols/configuration: `TestFinder`, `parse_test_name`, `find_tests`, contextmanager `chdir`; parses `# group:` header tags.
- Dependencies: filesystem scanning via `glob`, regex normalization of numeric test names.
- Integration role: Selection backend used by `check`.
- Risks: Assumes early `# group:` line presence; manual group file parsing can fail on malformed entries.
- Study notes: Understand this before modifying group semantics or naming conventions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/iotests.py`
- Purpose: Primary Python utility framework for script-style and unittest-style iotests.
- Important symbols/configuration: tool wrappers (`qemu_img`, `qemu_io`, `qemu_nbd`), filters, logging (`log`), temp path managers (`FilePath`, `file_path`), VM/QMP abstraction (`VM`), `QMPTestCase`, test init/verification (`script_initialize`, `main`).
- Dependencies: QEMU Python libs (`qemu.machine.qtest`, `qemu.qmp.legacy`), subprocess, environment set by `check`.
- Integration role: Core Python-side test harness and compatibility layer with bash-based conventions.
- Risks: Large surface area; env-coupled behavior; mixed script/unittest modes increase complexity.
- Study notes: Most important module for authoring new Python iotests and reusable helpers.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/linters.py`
- Purpose: CI entrypoint for pylint/mypy over Python iotest files.
- Important symbols/configuration: `SKIP_FILES`, `is_python_file`, `get_test_files`, `run_linter`, CLI `--pylint|--mypy`.
- Dependencies: Python tooling modules installed in environment.
- Integration role: Maintains baseline static quality while exempting known legacy files.
- Risks: Large skip list means uneven coverage; false confidence if critical files skipped.
- Study notes: Reducing `SKIP_FILES` is an obvious maintenance target.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/meson.build`
- Purpose: Meson integration to register iotests as TAP tests across formats/speeds.
- Important symbols/configuration: prerequisites (`have_tools`, non-Windows, bash>=4), format speed map, dry-run discovery via `check -n`, per-test timeout 180s.
- Dependencies: Meson, Python, built QEMU binaries including system emulators.
- Integration role: Bridges iotests into build-system test suites (`block`, `quick/slow/thorough`).
- Risks: Per-test registration can be expensive; dry-run discovery depends on `check` behavior.
- Study notes: Useful when tuning CI runtime and suite partitioning.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/mypy.ini`
- Purpose: mypy strictness profile for iotests Python code.
- Important symbols/configuration: strict flags (`disallow_any_generics`, `no_implicit_optional`, etc.), `scripts_are_modules = True`.
- Dependencies: mypy.
- Integration role: Defines static typing expectations used by `linters.py`.
- Risks: Strict settings may deter incremental typing without targeted ignores.
- Study notes: Good baseline if expanding typed coverage in helper modules.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/nbd-fault-injector.py`
- Purpose: Standalone fault-injecting NBD server for resilience testing.
- Important symbols/configuration: protocol structs/constants; `Rule` + `FaultInjectionSocket`; config-driven injection points (`neg1/export/request/reply/data`) and timing (`before/after/N bytes`).
- Dependencies: Python `socket`, `struct`, `configparser`; client tests that consume forced disconnects.
- Integration role: Supports negative-path tests by deterministically terminating connections at protocol stages.
- Risks: Minimal protocol scope, abrupt exits by design, single-process handling.
- Study notes: Strong reference for wire-level NBD handshake framing and request loop basics.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/pylintrc`
- Purpose: Pylint policy for iotests codebase.
- Important symbols/configuration: disables many style/complexity warnings, `max-line-length=79`, notes set to `FIXME`/`XXX`.
- Dependencies: pylint.
- Integration role: Aligns lint output with practical constraints of legacy and test-oriented code.
- Risks: Broad disables can hide maintainability issues.
- Study notes: Tighten gradually alongside skip-list reduction in `linters.py`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/qcow2.py`
- Purpose: Utility CLI to inspect/mutate qcow2 headers and extensions for testing.
- Important symbols/configuration: commands `dump-header`, `set-header`, `add/del-header-ext`, `set-feature-bit`; optional `-j` JSON dump mode; uses `QcowHeader`/`QcowHeaderExtension`.
- Dependencies: `qcow2_format.py`, direct read/write access to image file.
- Integration role: Test support tool for crafting qcow2 metadata states difficult to produce via regular qemu-img operations.
- Risks: Direct metadata mutation can produce invalid images if misused.
- Study notes: Useful for targeted corruption/feature-bit scenarios in format-level tests.

