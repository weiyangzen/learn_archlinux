# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/tests/remove-bitmap-from-backing.out

Source group: `group-036888-a650ae26754f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qemu-img-bitmaps.out`
- **Purpose:** Golden output for `qemu-img-bitmaps` coverage of persistent bitmap copy/merge/error behavior.
- **Important symbols/config:** Bitmap names `b0..b4`, flags (`auto`, `in-use`), granularity (`65536`, `524288`), backing chain, `--skip-broken-bitmaps`.
- **Dependencies:** `qemu-img` bitmap/info/convert/merge paths and qcow2 bitmap metadata support.
- **Integration role:** Validates CLI/user-visible behavior for bitmap preservation, non-qcow2 rejection, merge into backing, and inconsistent bitmap handling.
- **Risks:** Output is sensitive to exact error strings/order; inconsistent bitmap handling is regression-prone.
- **Study notes:** Key assertion: broken/in-use bitmaps must fail copy unless skipped; skipping should preserve only consistent bitmaps.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qemu-img-close-errors`
- **Purpose:** Reproduce close-time failures (especially dirty bitmap writeback) and ensure non-zero exit codes.
- **Important symbols/config:** Loop `max_bitmap in 6 7`; synthetic ENOSPC via raw wrapper with fixed `size=134217728`; operations: `commit`, `bitmap --add`, `bitmap --merge`.
- **Dependencies:** `common.rc/common.filter`, Linux/file/qcow2, `qemu-img`, `qemu-io`, PIPESTATUS-based exit checks.
- **Integration role:** Guards command exit semantics when close/inactivation fails, not only operation body.
- **Risks:** Tight coupling to qcow2 metadata footprint and ENOSPC timing; may vary if bitmap layout changes.
- **Study notes:** Distinguishes two failure phases: merge-close failure vs earlier commit-close failure.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qemu-img-close-errors.out`
- **Purpose:** Expected output for ENOSPC close-error scenarios with 6 vs 7 stale bitmaps.
- **Important symbols/config:** “Lost persistent bitmaps during inactivation… No space left on device”, commit/merge exit codes (`0/1` or `1/0`).
- **Dependencies:** Stable filtered node names and deterministic ENOSPC trigger.
- **Integration role:** Pins user-facing diagnostics and return codes.
- **Risks:** String or ordering drift can fail test despite equivalent semantics.
- **Study notes:** Confirms that close failures can surface as `Invalid argument` and still must flip tool exit status.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qom-set-drive`
- **Purpose:** Test runtime `qom-set` of `drive` property on `scsi-hd` with/without iothread context mismatch.
- **Important symbols/config:** Devices `iot` (on iothread) and `no-iot`; nodes `node0..node3`; QMP `qom-get/qom-set`.
- **Dependencies:** Python `iotests`, `QMPTestCase`, blockdev graph creation.
- **Integration role:** Verifies safe drive reassignment constraints around AIO context compatibility.
- **Risks:** QOM paths (`/machine/peripheral/...`) and device naming are brittle to topology changes.
- **Study notes:** Expected: cross-context move fails (`Different aio context`), same-context move succeeds.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qom-set-drive.out`
- **Purpose:** Golden QMP results for drive reassignment behavior.
- **Important symbols/config:** Error class `GenericError` for iothread mismatch; successful empty return `{}` for non-iothread case.
- **Dependencies:** Python unittest output (`Ran 1 tests`).
- **Integration role:** Locks external API behavior for qom-set drive changes.
- **Risks:** Error text exactness may change with refactors.
- **Study notes:** Confirms property remains unchanged after failed set (`node0` still reported).

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qsd-jobs`
- **Purpose:** qemu-storage-daemon-specific job lifecycle tests around shutdown and permission conflicts.
- **Important symbols/config:** Two scenarios: pending `block-commit` then `quit`; `block-stream` conflicting with writable NBD export on base node.
- **Dependencies:** `QSD` binary, QMP via stdio, Unix NBD socket, `common` filters.
- **Integration role:** Ensures QSD handles job cancellation/errors without crash and reports permission conflicts cleanly.
- **Risks:** Event ordering nondeterminism (explicitly filtered for first scenario).
- **Study notes:** Good example of block graph permission model (`write` shared/unshared conflict).

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qsd-jobs.out`
- **Purpose:** Expected QMP/event transcript for QSD job edge cases.
- **Important symbols/config:** `BLOCK_JOB_CANCELLED`, `JOB_STATUS_CHANGE`, permission conflict error on `fmt_base`, `BLOCK_EXPORT_DELETED`.
- **Dependencies:** Filtered timestamps/version.
- **Integration role:** Validates graceful teardown and precise error reporting.
- **Risks:** Event sequencing around `quit` may vary.
- **Study notes:** Stream job fails immediately due to export-held permissions; daemon still exits cleanly.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qsd-migrate`
- **Purpose:** End-to-end migration test where source/destination VMs use separate QSD instances exporting same disk via NBD with active/inactive handoff.
- **Important symbols/config:** `allow-inactive=true`, `blockdev-set-active`, migration capability `pause-before-switchover`, synchronization at MIGRATION `pre-switchover`.
- **Dependencies:** Python `iotests` VM + `QemuStorageDaemon`, Unix sockets for NBD and migration.
- **Integration role:** Exercises orchestration contract between VM migration and storage activation transfer.
- **Risks:** Timing/event race sensitivity; stale read window before destination activation is acknowledged in comments.
- **Study notes:** Core invariant: destination reads source-written data after activation and migration completion.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qsd-migrate.out`
- **Purpose:** Golden command/event log for QSD-assisted migration workflow.
- **Important symbols/config:** QMP `migrate`, `migrate-continue`, successful `blockdev-set-active` toggles, qemu-io verification patterns `0x11` then `0x22`.
- **Dependencies:** Filtered socket paths and perf values.
- **Integration role:** Confirms no I/O break during switchover and post-migration writeability.
- **Risks:** If migration phase/event names or qemu-io output format changes, expectation drifts.
- **Study notes:** Source read remains valid while inactive; destination becomes authoritative after activation.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/regression-vhdx-log`
- **Purpose:** Regression for VHDX BAT-log bug where updating first BAT entry corrupted subsequent entries.
- **Important symbols/config:** Writes at `32M` then `0`, verifies read at `32M`, then `_check_test_img`.
- **Dependencies:** Generic format/protocol support except `subformat=streamOptimized`.
- **Integration role:** Protects metadata update ordering/integrity in VHDX logging path.
- **Risks:** Minimal functional assertions; relies on checker catching latent corruption.
- **Study notes:** Targeted pattern reproducer: nonadjacent writes trigger potential BAT sector corruption.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/regression-vhdx-log.out`
- **Purpose:** Expected successful regression run output.
- **Important symbols/config:** “No errors were found on the image.”
- **Dependencies:** `qemu-io` + image check tooling.
- **Integration role:** Baseline that reproducer no longer corrupts image.
- **Risks:** Could miss subtle data issues not covered by current pattern/check depth.
- **Study notes:** Small but high-signal guard against a past corruption bug.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/remove-bitmap-from-backing`
- **Purpose:** Verify persistent bitmap removal on backing node fails in read-only mode and succeeds after reopen RW.
- **Important symbols/config:** `block-dirty-bitmap-remove`, `blockdev-reopen` toggling `read-only`, base node named `base`.
- **Dependencies:** qcow2 only; Python `iotests`; `qemu_img_info` introspection.
- **Integration role:** Tests mutability/permissions plumbing for persistent metadata on backing files.
- **Risks:** Depends on explicit node naming via `backing.node-name=base`; reopen behavior changes can affect test.
- **Study notes:** Final check reads image metadata on disk, not only runtime state.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/remove-bitmap-from-backing.out`
- **Purpose:** Golden QMP output for RO failure then RW success.
- **Important symbols/config:** Error text “readonly and cannot be modified”; successful `{}` response after reopen.
- **Dependencies:** QMP command formatting and filters.
- **Integration role:** Pins user-visible enforcement of bitmap mutability rules.
- **Risks:** Error wording drift.
- **Study notes:** Confirms policy is enforced at node access mode, not bitmap object alone.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/reopen-file`
- **Purpose:** Test `blockdev-reopen` changing a format node’s `file` child from `file` to `raw(file)` wrapper.
- **Important symbols/config:** Nodes `format`, `file`, `raw`; post-reopen I/O via HMP `qemu-io`.
- **Dependencies:** Python unittest, broad format coverage list, protocol `file`.
- **Integration role:** Verifies dynamic graph rewiring for format driver children without breaking I/O.
- **Risks:** Silent regressions possible if reopen succeeds but data path breaks (partly mitigated by pattern read/write).
- **Study notes:** TearDown scans VM log for pattern verification failures, adding a secondary integrity guard.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/reopen-file.out`
- **Purpose:** Minimal pass indicator for reopen-file unittest.
- **Important symbols/config:** `Ran 1 tests`, `OK`.
- **Dependencies:** Python test harness.
- **Integration role:** Signals no regressions in reopen-file scenario.
- **Risks:** No explicit error transcript; debugging requires rerun with logs.
- **Study notes:** Acts as smoke test outcome artifact.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/resize-below-filter`
- **Purpose:** Validate size propagation when resizing nodes below/within filter stacks.
- **Important symbols/config:** Graph includes `compress` and two `throttle` nodes (`thr0` via compress, `thr1` direct), `query-named-block-nodes`.
- **Dependencies:** qcow2 + file; QMP `block_resize`.
- **Integration role:** Checks that virtual size stays coherent across multiple filter branches.
- **Risks:** Assumes fixed node count/order semantics (`len(nodes)==5`); could break with extra internal nodes.
- **Study notes:** Exercises resize from three entry points (`thr0`, `comp0`, `node0`) and expects global consistency.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/resize-below-filter.out`
- **Purpose:** Pass artifact for resize-below-filter.
- **Important symbols/config:** Single unittest passed.
- **Dependencies:** Python harness.
- **Integration role:** Confirms no regressions in filter-chain resize propagation.
- **Risks:** Output alone doesn’t reveal intermediate size assertions.
- **Study notes:** Requires source script for behavioral detail.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/resize-below-raw`
- **Purpose:** Test resize behavior when a raw-like layer has optional fixed `size` and/or `offset` over file node.
- **Important symbols/config:** Base class with variants: unlimited, zero offset, fixed size, non-zero offset; `block_resize` on `file0` and `node0`.
- **Dependencies:** raw format + file protocol; `query-named-block-nodes`.
- **Integration role:** Encodes permission and geometry rules: unshared `RESIZE`, fixed-size constraints, offset-adjusted visible size.
- **Risks:** Subtle semantics (virtual vs underlying file size) can regress with block layer permission changes.
- **Study notes:** Useful reference for expected behavior matrix across `size`/`offset` combinations.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/resize-below-raw.out`
- **Purpose:** Pass artifact for four resize-below-raw subtests.
- **Important symbols/config:** `Ran 4 tests`.
- **Dependencies:** Python unittest harness.
- **Integration role:** Confirms the full behavior matrix remains stable.
- **Risks:** No direct logging of failed QMP calls; inferred via asserted sizes.
- **Study notes:** Pair with script comments for why certain resizes “fail” by design.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/stream-error-on-reset`
- **Purpose:** Regression test for crash/segfault risk when stream job completes during `blk_drain()` triggered by device reset.
- **Important symbols/config:** Throttled base (`x-bps-total=data_size`), `blkdebug` one-shot `pwritev` error on top, `system_reset` when job enters `running`.
- **Dependencies:** qtest VM with `-accel tcg`, virtio-scsi, QMP job events.
- **Integration role:** Hardens block-job completion path under drain/reset reentrancy.
- **Risks:** Race-sensitive loop on `JOB_STATUS_CHANGE`; depends on timing assumptions.
- **Study notes:** Test success criterion is “no crash” plus eventual `status: null`.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/stream-error-on-reset.out`
- **Purpose:** Pass artifact for stream-on-reset regression.
- **Important symbols/config:** Single test `OK`.
- **Dependencies:** Python harness.
- **Integration role:** Indicates stability of drain-time job completion path.
- **Risks:** No rich trace; failures need manual reproduction with verbose logs.
- **Study notes:** Smoke-style output, behavior detail is in script.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/stream-unaligned-prefetch`
- **Purpose:** Regression for stream prefetch path when unaligned read needs padding and `qiov` is NULL.
- **Important symbols/config:** Base cluster size `32K`, top `64K`, top wrapped in `compress` filter to enforce alignment constraints.
- **Dependencies:** qcow2 + file; block-stream job via QMP.
- **Integration role:** Covers corner case in stream prefetch buffer handling.
- **Risks:** Very targeted crash-path test; may not validate data correctness beyond non-failure.
- **Study notes:** Configuration intentionally forces alignment mismatch across backing chain.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/stream-unaligned-prefetch.out`
- **Purpose:** Pass artifact for unaligned prefetch regression.
- **Important symbols/config:** `Ran 1 tests`, `OK`.
- **Dependencies:** Python harness.
- **Integration role:** Guards against recurrence of NULL-qiov alignment bug.
- **Risks:** No event/data transcript.
- **Study notes:** Keep paired with script for rationale and trigger setup.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/stream-under-throttle`
- **Purpose:** Reproduce/guard stream behavior beneath stacked throttle filters (issue-linked scenario).
- **Important symbols/config:** Custom `TcgVM` to force `-accel tcg` precedence; throttle groups limited/unlimited; stream device is underlying `unthrottled-node`.
- **Dependencies:** asyncio, Python `iotests`, formats with backing support + required throttle.
- **Integration role:** Ensures stream jobs progress/complete under throttle-layered graph without hang.
- **Risks:** Timeout-based failure can be environment-sensitive.
- **Study notes:** Explicit catch of `asyncio.TimeoutError` kills VM to avoid teardown deadlock.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/stream-under-throttle.out`
- **Purpose:** Pass artifact for throttle-stack stream regression.
- **Important symbols/config:** 1 test passed.
- **Dependencies:** unittest harness.
- **Integration role:** Confirms no deadlock/timeouts in this graph pattern.
- **Risks:** Lacks timing/perf detail.
- **Study notes:** Behavioral confidence comes from `run_job` completion within timeout.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/vvfat`
- **Purpose:** Comprehensive functional test suite for `vvfat` block driver by validating FAT16/MBR layout and read/write semantics through NBD.
- **Important symbols/config:** Creates host directory tree; blockdev `driver=vvfat, fat-type=16, rw=true, dir=...`; dirty bitmap `bitmap0`; NBD export with bitmap; helper classes `MBR`, `Fat16`, `DIRENTRY_SIZE`.
- **Dependencies:** `fat16` helper module, `QemuIoInteractive`, filesystem operations, QMP NBD server commands.
- **Integration role:** High-coverage behavioral contract for vvfat translation layer between host files and virtual FAT disk.
- **Risks:** Heavy test with many moving parts (parsing qemu-io hex dumps, temp files, host fs case/metadata quirks); could be flaky on unusual filesystems.
- **Study notes:** Strong coverage of cluster allocation/truncation edge cases, including non-contiguous mappings and new file creation.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/vvfat.out`
- **Purpose:** Pass artifact for vvfat suite.
- **Important symbols/config:** `Ran 16 tests`.
- **Dependencies:** Python unittest harness.
- **Integration role:** Indicates broad vvfat behavior remains intact across metadata and data-path operations.
- **Risks:** No per-test output; diagnosing regressions requires rerun.
- **Study notes:** High-value indicator because it aggregates many FAT16 operations.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/write-zeroes-unmap`
- **Purpose:** Compare zero-write behaviors (`write -z`, `write -zu`, actual zero pattern) under `discard`/`detect-zeroes` options.
- **Important symbols/config:** Raw/file Linux-only; disk usage check via `du -sh`; monitor-driven `qemu-io` commands.
- **Dependencies:** `qemu-system` monitor, `qemu-io`, common filters, sparse-file behavior on host FS.
- **Integration role:** Validates when zeroing translates into allocation vs punch-hole/unmap semantics.
- **Risks:** Disk usage assertions can depend on host filesystem accounting.
- **Study notes:** Critical expected case: only `discard=on` + `write -zu` yields fully sparse (`0`) file.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/write-zeroes-unmap.out`
- **Purpose:** Golden output for zero/unmap behavior matrix.
- **Important symbols/config:** Most scenarios show `1.0M`; final `discard=on` + `-zu` shows `0`.
- **Dependencies:** Filtered QEMU banner/output and host `du`.
- **Integration role:** Locks user-visible semantics of zero/unmap flags.
- **Risks:** Sparse accounting may vary across environments if test portability assumptions break.
- **Study notes:** Distinguishes logical zeroing from physical space reclamation.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/zoned`
- **Purpose:** Validate zone management commands against Linux `null_blk` zoned device via `host_device`.
- **Important symbols/config:** Requires passwordless `sudo`; module `null_blk zoned=1`; commands `zrp`, `zo`, `zc`, `zf`, `zrs`, `zap`.
- **Dependencies:** Linux kernel module tooling, `/dev/nullb0`, qemu-io image-opts.
- **Integration role:** End-to-end test of zoned block command plumbing and zone state transitions.
- **Risks:** Host-coupled and privileged; failures can stem from environment/module availability rather than QEMU logic.
- **Study notes:** Good operational reference for zone condition transitions and append write pointer movement.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/zoned.out`
- **Purpose:** Expected transcript of zoned operations and state transitions.
- **Important symbols/config:** `zcond` changes (`1` empty/closed-like, `3` open, `14` full), `wptr` increments after `zap`.
- **Dependencies:** Deterministic null_blk geometry (`0x80000` zone length).
- **Integration role:** Verifies zone reports reflect management commands and append semantics.
- **Risks:** Numeric zone condition encoding is opaque; interpretation may require spec lookup.
- **Study notes:** Shows append returns actual appended sector and monotonically advances zone write pointer.

