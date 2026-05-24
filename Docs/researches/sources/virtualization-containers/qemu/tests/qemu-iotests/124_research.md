# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/124

Source group: `group-036876-583d62261921`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/124](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/124)
- **Purpose:** Python iotest suite for incremental `drive-backup` correctness, bitmap lifecycle, transactional behavior, and failure recovery.
- **Important symbols/config:** `Bitmap`, `TestIncrementalBackupBase`, helper builders (`transaction_*`), `create_incremental()`, `check_backups()`, blkdebug error injection, bitmap granularity variants, grouped transaction completion mode.
- **Dependencies:** `iotests` harness (`VM`, `QMPTestCase`, `qemu_img`, `qemu_io`), QMP events (`BLOCK_JOB_*`, `JOB_STATUS_CHANGE`), `qemu.qmp.qmp_client.ExecuteError`.
- **Integration role:** Regression net for dirty bitmap semantics and block job state transitions across success/failure/pause-resume paths.
- **Risks:** Event-order sensitivity, hard-coded bitmap counters (`458752`), dependence on specific job-status event draining behavior.
- **Study notes:** Good reference for building robust QMP backup tests with explicit event assertions and reference-image comparisons.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/124.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/124.out)
- **Purpose:** Golden result for test 124.
- **Signals:** `Ran 13 tests`, `OK`.
- **Integration role:** Confirms broad incremental-backup matrix passes.
- **Risk note:** Any additional logging/event noise can break strict output matching.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/125](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/125)
- **Purpose:** Validates qcow2 preallocation behavior during growth and unaligned resize scenarios.
- **Important symbols/config:** loops over `cluster_size` (512, 64k), growth deltas (16/48/80 KiB), create/grow prealloc modes (`off/metadata/falloc/full`), XFS fallocate self-check gate, unaligned backing-file resize checks.
- **Dependencies:** `common.rc/filter`, `qemu-img`, `qemu-io`, host FS semantics (`fallocate`, `stat`, disk usage).
- **Integration role:** Protects guarantees that preallocated regions do not expand host allocation on first writes.
- **Risks:** FS-specific behavior; test intentionally skips on broken fallocate implementations.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/125.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/125.out)
- **Purpose:** Expected output matrix for preallocation growth tests.
- **Signals:** Large combinational run with no `ERROR` lines; final `*** done`.
- **Integration role:** Baseline for many cache/allocation-sensitive paths.
- **Risk note:** Highly verbose output makes diffs noisy for minor formatting changes.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/126](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/126)
- **Purpose:** Ensures colons in filenames are not misparsed as protocol separators.
- **Important symbols/config:** plain vs `file:`-prefixed paths, relative backing resolution with colon-containing names.
- **Dependencies:** image formats with backing support (`qcow`, `qcow2`, `qed`, `vmdk`), `file` protocol.
- **Integration role:** Guards filename/protocol parsing and backing path resolution correctness.
- **Risks:** Relative `file:` semantics are intentionally tricky; comments document non-tested weird case.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/126.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/126.out)
- **Purpose:** Golden output for colon filename handling.
- **Signals:** Correct formatting/opening and expected `actual path` resolutions.
- **Integration role:** Confirms parser distinguishes protocol prefix vs literal colon.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/127](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/127)
- **Purpose:** Mirror-with-dataplane regression test using iothread/scsi datapath.
- **Important symbols/config:** `drive-mirror sync=top mode=existing`, `virtio-scsi` + `scsi-hd`, waits for `BLOCK_JOB_READY` then completes.
- **Dependencies:** `common.qemu`, qmp command sender, scsi-capable device availability checks.
- **Integration role:** Verifies mirror job sequencing and AioContext assignment stability in dataplane mode.
- **Risks:** Event timing/race if job finishes too quickly (mitigated by seed write).

### [sources/virtualization-containers/qemu/tests/qemu-iotests/127.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/127.out)
- **Purpose:** Expected QMP event trace for test 127.
- **Signals:** Job status progression `created -> running -> ready -> waiting -> pending -> concluded/null`.
- **Integration role:** Canonical ordering reference for this mirror path.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/128](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/128)
- **Purpose:** Confirms `--nocache` (O_DIRECT path) open succeeds even if underlying I/O returns EIO.
- **Important symbols/config:** dmsetup `error` target device, root/sudo probing, read command via wrapper.
- **Dependencies:** Linux + `dmsetup`, permission model (root or passwordless sudo).
- **Integration role:** Regression for open-vs-read error handling boundary.
- **Risks:** Privilege/environment dependent; may be `_notrun` in restricted CI.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/128.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/128.out)
- **Purpose:** Golden output for EIO device read.
- **Signals:** `read failed: Input/output error` then `*** done`.
- **Integration role:** Confirms failure occurs at read, not open.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/129](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/129)
- **Purpose:** Validates VM `stop` does not accidentally drain/finish running block jobs.
- **Important symbols/config:** throttled source via `throttle-group`, tests `drive-mirror`, `drive-backup`, `block-commit`; asserts `query-block-jobs` remains `running`.
- **Dependencies:** Python iotests QMP harness, throttle filter driver.
- **Integration role:** Protects stop/drain semantics in block layer.
- **Risks:** Depends on throttling effectiveness to keep jobs in-flight.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/129.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/129.out)
- **Purpose:** Golden unittest result.
- **Signals:** `Ran 3 tests`, `OK`.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/130](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/130)
- **Purpose:** Ensures temporary backing overrides do not rewrite persistent qcow2 backing metadata during header updates.
- **Important symbols/config:** HMP `commit`, `qemu-io open -o backing.file.filename=...`, `lazy-refcounts=on`.
- **Dependencies:** qcow2 on Linux; incompat with `compat=0.10`.
- **Integration role:** Prevents accidental backing-file metadata corruption from runtime overrides.
- **Risks:** Narrowly tied to header-update codepaths (`bdrv_make_empty`, dirty-bit updates).

### [sources/virtualization-containers/qemu/tests/qemu-iotests/130.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/130.out)
- **Purpose:** Expected output proving original backing path is preserved.
- **Signals:** No unintended backing insertion; overridden cases still report original `backing file ...orig`.
- **Integration role:** Validates metadata persistence contract.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/131](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/131)
- **Purpose:** Broad Parallels format validation for read/write/discard/write-zeroes/corruption recovery/backing allocation.
- **Important symbols/config:** derives cluster size from header field, corrupts `inuse_offset`, uses `qemu-img map` transitions, explicit backing via image-opts.
- **Dependencies:** parallels format driver, Linux helpers (`peek_file_le`, `poke_file`).
- **Integration role:** Regression suite for allocation map correctness and hole handling.
- **Risks:** Heavy reliance on exact mapping behavior and Parallels format quirks.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/131.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/131.out)
- **Purpose:** Golden output for Parallels checks.
- **Signals:** successful reads/writes, repair message, expected map hole transitions.
- **Integration role:** Confirms format behavior after discard/write-zeroes and backing-allocation regression case.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/132](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/132)
- **Purpose:** Tests mirror correctness when source receives discard (`unmap`) during job.
- **Important symbols/config:** source opened with `discard=unmap`; run `drive-mirror`, issue `discard`, complete job, compare images.
- **Dependencies:** Python iotests, `compare_images`.
- **Integration role:** Guards copy-on-mirror consistency with in-flight discard semantics.
- **Risks:** Timing-sensitive interaction between mirror copy and discard command.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/132.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/132.out)
- **Purpose:** Golden single-test result.
- **Signals:** `Ran 1 tests`, `OK`.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/133](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/133)
- **Purpose:** Reopen API validation for immutable options, flag/option conflicts, and input validation.
- **Important symbols/config:** `qemu-io reopen` with `node-name`, `driver`, `-r/-w/-c` vs options, non-string options via `json:`.
- **Dependencies:** qcow2 + file/fuse, `qemu-io`.
- **Integration role:** Enforces strict reopen contract and error diagnostics.
- **Risks:** Error text is part of expected behavior; wording changes can break output.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/133.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/133.out)
- **Purpose:** Expected error/acceptance messages for reopen validation.
- **Signals:** clear negatives (`Cannot change...`, `expects 'on' or 'off'`) and successful no-output sections.
- **Integration role:** Golden UX/validation surface for reopen parser.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/134](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/134)
- **Purpose:** Verifies encrypted qcow/qcow2 read/write paths using raw block pread/pwrite style operations.
- **Important symbols/config:** secrets (`sec0`), `encrypt.key-secret`, pattern writes/reads, wrong-secret negative check.
- **Dependencies:** `_require_secret`, `qemu-io --image-opts`.
- **Integration role:** Regression for encryption data path and key correctness.
- **Risks:** Depends on secret plumbing and deterministic pattern verification behavior.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/134.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/134.out)
- **Purpose:** Golden output for encryption flow.
- **Signals:** normal reads/writes succeed; wrong password yields pattern verification failure.
- **Integration role:** Confirms crypto path works and rejects mismatched key material logically.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/135](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/135)
- **Purpose:** Security/robustness check for VPC image with oversized Max Table Entries.
- **Important symbols/config:** sample image `afl5.img.bz2`, `qemu-img info`.
- **Dependencies:** vpc format, sample corpus helper.
- **Integration role:** Prevents unsafe resource handling on malformed headers.
- **Risks:** Tied to exact error detection message/path.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/135.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/135.out)
- **Purpose:** Golden negative output.
- **Signals:** explicit refusal: `Max Table Entries too large (1073741825)`.
- **Integration role:** Confirms defensive open-time validation.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/136](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/136)
- **Purpose:** Comprehensive block statistics accounting test suite (bytes/ops/latency/fail/invalid/interval stats).
- **Important symbols/config:** `interval_length`, synthetic op latency, `stats-account-invalid/failed`, blkdebug injected failures at fixed sector.
- **Dependencies:** qtest clock stepping, `query-blockstats`, drivers `null-aio` and `null-co`.
- **Integration role:** Validates observability/telemetry correctness in block subsystem.
- **Risks:** Assumes stable latency model constants and qtest timing semantics.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/136.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/136.out)
- **Purpose:** Golden unittest summary for stats suite.
- **Signals:** `Ran 35 tests`, `OK`.
- **Integration role:** Indicates broad combinational stats coverage is healthy.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/137](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/137)
- **Purpose:** qcow2 reopen option matrix test, including transactional semantics on mixed valid/invalid options.
- **Important symbols/config:** many qcow2 knobs (`lazy-refcounts`, discard passing, overlap-check hierarchy, cache sizes, cache clean interval), crash dirty-bit check, corruption detection check via manual metadata poke.
- **Dependencies:** `qemu-io`, `_qcow2_dump_header`, Linux signal handling.
- **Integration role:** Protects reopen option validation and “all-or-nothing” behavior expectations.
- **Risks:** Sensitive to exact validation messages and option interaction rules.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/137.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/137.out)
- **Purpose:** Expected output for valid/invalid reopen scenarios and semantic checks.
- **Signals:** clear parser errors, dirty-bit remains unset after invalid compound reopen, corruption detection still triggers on bad metadata.
- **Integration role:** Confirms transaction-like behavior of reopen updates.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/138](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/138)
- **Purpose:** qcow2 `qemu-img check` regression tests for extreme cluster indexing and repair accounting.
- **Important symbols/config:** 512-byte cluster image, manually forged huge L2 reference, leak+corruption injection in refcount/L1, JSON `-fixed` report filtering.
- **Dependencies:** qcow2 internals helpers (`peek_file_be`, `poke_file_be`), Linux, specific refcount format constraints.
- **Integration role:** Ensures checker bounds checks and repair counters are robust/visible.
- **Risks:** Deeply format-internal; brittle to metadata layout or checker wording changes.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/138.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/138.out)
- **Purpose:** Golden error/repair output.
- **Signals:** bounded error instead of OOM path, then `corruptions-fixed: 1`, `leaks-fixed: 1`.
- **Integration role:** Verifies checker diagnostics and fix accounting.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/139](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/139)
- **Purpose:** QMP `blockdev-del` behavior matrix across references from devices, snapshots, jobs, and composite drivers.
- **Important symbols/config:** helpers for node lifecycle (`addBlockDriverState`, `delBlockDriverState`), device attach/eject/insert, snapshot/mirror flows, blkdebug/blkverify/quorum cases.
- **Dependencies:** `query-named-block-nodes`, various QMP commands (`blockdev-*`, `device_add/del`, `eject`).
- **Integration role:** Defines when node deletion must fail vs succeed based on reference graph ownership.
- **Risks:** Contains known FIXME behavior (missing refs in snapshot-sync/mirror) that may change with implementation updates.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/139.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/139.out)
- **Purpose:** Golden unittest summary.
- **Signals:** `Ran 9 tests`, `OK`.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/140](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/140)
- **Purpose:** Ensures `eject` of BlockBackend withdraws NBD export.
- **Important symbols/config:** starts unix NBD server, exports `drv`, verifies read, ejects, expects `BLOCK_EXPORT_DELETED`, reconnection failure.
- **Dependencies:** `common.qemu`, NBD client via `qemu-io`, Linux socket path.
- **Integration role:** Regression for export lifecycle coupling to backend media.
- **Risks:** Order of `return` vs event is nondeterministic (handled explicitly).

### [sources/virtualization-containers/qemu/tests/qemu-iotests/140.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/140.out)
- **Purpose:** Golden event/output trace.
- **Signals:** successful initial read, `BLOCK_EXPORT_DELETED`, later “Requested export not available”.
- **Integration role:** Confirms export is removed promptly on eject.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/141](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/141)
- **Purpose:** Pythonized regression for eject/delete behavior while block jobs are still active/ready/cancellable.
- **Important symbols/config:** context-manager `TestCase`, backing chain (`bottom<-middle<-top`), job variants (`drive-backup`, `drive-mirror`, `block-commit`, `block-stream`), expected cancel event differs by job state.
- **Dependencies:** iotests logging/filter stack, QMP events, `blockdev-add/del` lifecycle.
- **Integration role:** Enforces busy-node protection and cleanup path correctness around jobs.
- **Risks:** Heavy event-state dependence (`READY` vs `CANCELLED/COMPLETED` distinctions).

### [sources/virtualization-containers/qemu/tests/qemu-iotests/141.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/141.out)
- **Purpose:** Golden QMP transcript for test 141.
- **Signals:** first `blockdev-del` fails while job exists, cancel event emitted as expected per job type, second delete succeeds.
- **Integration role:** Provides authoritative busy-reference error strings and event outcomes.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/142](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/142)
- **Purpose:** Exhaustive cache-mode inheritance and reopen behavior test across root/children/referenced nodes.
- **Important symbols/config:** cache knobs (`direct`, `writeback`, `no-flush`), live snapshot reopen, qemu-io reopen flags/options, JSON-protocol explicit child options, unaligned I/O after O_DIRECT toggles.
- **Dependencies:** O_DIRECT support, qcow2 + file/fuse, monitor-driven scripted `info block`.
- **Integration role:** Defines inheritance boundaries and persistence after reopen/snapshot transitions.
- **Risks:** Very output-sensitive and environment-sensitive (cache mode support, protocol option errors).

### [sources/virtualization-containers/qemu/tests/qemu-iotests/142.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/142.out)
- **Purpose:** Large golden matrix for cache behavior.
- **Signals:** expected cache-mode strings for each node and expected option rejection errors; unaligned reads remain successful across direct-mode toggles.
- **Integration role:** Ground truth for nuanced cache inheritance semantics.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/143](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/143)
- **Purpose:** Ensures connecting to non-existent NBD exports yields client error, not server crash.
- **Important symbols/config:** tests normal missing name and max-length (4096) export name.
- **Dependencies:** generic format/proto, NBD server start via QMP, `qemu-io` NBD URL open.
- **Integration role:** Negative-path robustness for NBD name handling.
- **Risks:** Error text truncation/formatting may vary (partially normalized with `sed`).

### [sources/virtualization-containers/qemu/tests/qemu-iotests/143.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/143.out)
- **Purpose:** Golden output for NBD missing-export behavior.
- **Signals:** two “Requested export not available” errors; server remains alive and quits cleanly.
- **Integration role:** Confirms no crash/regression in handshake rejection path.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/144](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/144)
- **Purpose:** Regression for sequence: live snapshot -> active commit -> live snapshot (BZ 1300209).
- **Important symbols/config:** `blockdev-snapshot-sync`, `block-commit`, wait `JOB_STATUS_CHANGE` + `BLOCK_JOB_READY`, `block-job-complete`.
- **Dependencies:** qmp-mode command harness from `common.qemu`.
- **Integration role:** Validates chain state remains sane after commit and supports subsequent snapshot creation.
- **Risks:** Event ordering assumptions and dependence on job transitions to `null`.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/144.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/144.out)
- **Purpose:** Golden trace for BZ1300209 scenario.
- **Signals:** both snapshots succeed, commit reaches `READY` and completes with normal job status transitions.
- **Integration role:** Evidence the problematic sequence no longer fails.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/145](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/145)
- **Purpose:** Smoke test for compatibility of `-incoming` with `-snapshot`.
- **Important symbols/config:** supports both legacy/image-opts drive arg forms, optional secret object for encrypted images.
- **Dependencies:** generic format/proto path, HMP monitor startup.
- **Integration role:** Guards command-line option interaction at startup.
- **Risks:** Minimal behavioral assertions (start/quit only), so deep migration behavior is not tested.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/145.out](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/145.out)
- **Purpose:** Golden smoke output.
- **Signals:** VM starts monitor and exits cleanly.
- **Integration role:** Confirms no startup conflict between these options.

### [sources/virtualization-containers/qemu/tests/qemu-iotests/146](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qemu-iotests/146)
- **Purpose:** Validates VPC/VHD creator-size autodetection and explicit override (`force_size_calc=chs/current_size`) on sample images and newly created images.
- **Important symbols/config:** sample images (`virtualpc`, `hyperv2012r2`, `d2v`), `qemu-img map --image-opts`, creation with and without `-o force_size`.
- **Dependencies:** VPC driver, sample image corpus, Linux.
- **Integration role:** Regression for VHD size interpretation compatibility across producer ecosystems.
- **Risks:** No `.out` shown in this work item, so expected canonical output for this case is not available here; behavior comparison must rely on local run artifacts.

