# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/210

Source group: `group-036879-5b0f44ff7859`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/179.out`
- **Purpose:** Golden output for test 179, validating `write zeroes + unmap` behavior and allocation maps across many offsets/ranges.
- **Important signals:** Alternating `present/zero/data` map segments, depth transitions (`depth:0` to `depth:1` near backing visibility), and `No errors were found on the image`.
- **Integration role:** Acts as regression oracle for how zero writes are represented (allocated-zero vs unallocated-zero vs data) and for cache optimization subtest stability.
- **Risks/study notes:** Highly sensitive to block-status semantics and map formatting; filtered placeholders (`OFFSET`, timing) hide nondeterminism while still enforcing structural correctness.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/181`
- **Purpose:** Bash test for postcopy live migration with shared storage, then verifies destination I/O via guest BlockBackend.
- **Important symbols/config:** `MIG_SOCKET`, `qemu_comm_method="monitor"`, `migrate_set_capability postcopy-ram on`, throttled migration (`max-bandwidth 4k`), `_notrun` path if unsupported.
- **Dependencies:** `common.rc`, `common.filter`, `common.qemu`; requires Linux, generic proto, excludes formats without live migration.
- **Integration role:** Covers monitor-command migration flow plus post-migration block permission correctness.
- **Risks/study notes:** Timing-sensitive (`info migrate` polling); explicit comment guards against testing wrong backend path (node-name vs guest backend).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/181.out`
- **Purpose:** Expected transcript for test 181.
- **Important signals:** Source write/read (`0x55`) succeeds pre-migration; destination read/write (`0x55` then `0x66`) succeeds post-migration; image check passes.
- **Integration role:** Confirms migration and storage handoff correctness without surfacing monitor noise.
- **Risks/study notes:** Minimal output intentionally omits migration internals; relies on pass/fail of key I/O probes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/182`
- **Purpose:** Tests qcow2 POSIX file locking behavior, reopen permission sharing, and lock-drop robustness during shutdown.
- **Important symbols/config:** `file.locking=on`, second QEMU expected failure, QMP `blockdev-add`, `blockdev-snapshot-sync`, `nbd-server-start/add`.
- **Dependencies:** Linux, `qcow2`, `file` protocol, `common.qemu`.
- **Integration role:** Regression for permission-sharing bug during reopen/snapshot transitions.
- **Risks/study notes:** Error-text filtering strips host-specific warnings; test intent is lock semantics, not warning wording.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/182.out`
- **Purpose:** Golden output for lock/reopen scenarios.
- **Important signals:** Second process fails with `Failed to get "write" lock`; reopen + NBD attach succeeds; quit after deleting image is non-fatal.
- **Integration role:** Verifies both exclusion (multi-writer prevention) and correct shared-permission retention across reopen.
- **Risks/study notes:** Depends on exact lock failure string and QMP return/error structure.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/184`
- **Purpose:** Exercises throttle filter block driver QMP interface and ThrottleGroup property semantics.
- **Important symbols/config:** `object-add` `throttle-group`, `blockdev-add` with `driver=throttle`, `qom-get/set` on `limits`.
- **Dependencies:** Linux; requires `throttle` driver and `qemu-img` throttle support.
- **Integration role:** API-contract regression for creation, introspection, mutation, and validation errors.
- **Risks/study notes:** Negative tests enforce strict incompatibilities (total vs read/write iops, immutable properties, missing `throttle-group`).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/184.out`
- **Purpose:** Reference output for throttle interface behavior.
- **Important signals:** `query-named-block-nodes` shows throttle layering, `qom-set` updates `iops-total`, and expected `GenericError` cases.
- **Integration role:** Locks QMP schema/behavior for throttle objects and block nodes.
- **Risks/study notes:** Heavily filtered timestamps/version; semantic field presence still critical.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/185`
- **Purpose:** Validates VM shutdown while multiple block jobs are running, including cancellation semantics and event ordering.
- **Important symbols/config:** Jobs: `block-commit`, active commit, `drive-mirror`, `drive-backup`, `block-stream`; low `speed=65536` for deterministic offsets.
- **Dependencies:** Linux, qcow2/file; uses QSD (`$QSD`) and NBD for throttled-target scenarios.
- **Integration role:** Major regression harness for block job lifecycle (`created/running/.../aborting/concluded/null`) during `quit`.
- **Risks/study notes:** Explicitly timing-dependent (`sleep 0.5`, event waits); comments explain why offsets/events are expected and where filtering is required.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/185.out`
- **Purpose:** Golden output for all shutdown-with-active-job variants.
- **Important signals:** For each job type, `SHUTDOWN` then cancellation/completion events with expected `len/offset/type`; throttled QSD cases reach `BLOCK_JOB_READY` then cancel on quit.
- **Integration role:** Encodes nuanced event choreography across legacy and modern block-job APIs.
- **Risks/study notes:** Offset filtering in throttled cases acknowledges race while preserving cancellation guarantees.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/186`
- **Purpose:** Exhaustive `info block` coverage over many `-drive`, `-blockdev`, and device-attachment combinations.
- **Important symbols/config:** `check_info_block`, device sets (`removable`, `fixed`), `null-co`, machine must be `pc`.
- **Dependencies:** qcow2, file/fuse, `virtio-scsi-pci`, `null-co`.
- **Integration role:** UI/diagnostic stability test for HMP `info block` mapping of BlockBackends, node names, and attachment paths.
- **Risks/study notes:** Output path/node IDs are filtered; still sensitive to attachment semantics and removable-media flags.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/186.out`
- **Purpose:** Expected `info block` dumps for all tested topologies.
- **Important signals:** Correct labels (`[not inserted]`, `Attached to`, cache mode), duplicate backend entries in `if=none` corner case, read-only cdrom reporting.
- **Integration role:** Prevents regressions in human-facing block topology introspection.
- **Risks/study notes:** Large baseline; small formatting changes can break comparisons.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/187`
- **Purpose:** Checks runtime reopen transitions between read-only and read-write using `qemu-io`.
- **Important symbols/config:** `reopen -w`, `reopen -r`; both RO→RW and RW→RO→RW paths.
- **Dependencies:** qcow2, file/fuse.
- **Integration role:** Verifies permission mode toggling at block-node level.
- **Risks/study notes:** Simple but critical for CLI workflows relying on reopen mutability.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/187.out`
- **Purpose:** Golden output for reopen mode switching.
- **Important signals:** Writes fail with `Block node is read-only` in RO states and succeed after RW reopen.
- **Integration role:** Confirms expected enforcement and reversibility of access mode.
- **Risks/study notes:** Error string stability matters.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/188`
- **Purpose:** Tests LUKS qcow2 read/write via plain pread/pwrite path plus wrong-key failure and preallocation zero-init behavior.
- **Important symbols/config:** `secret` objects (`sec0`, `sec0` wrong alt), `--image-opts` with `encrypt.key-secret`, `qemu-img convert/compare`.
- **Dependencies:** qcow2/file/Linux, `_require_working_luks`.
- **Integration role:** Crypto-path regression for data I/O and open/authentication behavior.
- **Risks/study notes:** Includes subtle `has_zero_init` preallocation assertion via convert+compare rather than direct metadata inspection.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/188.out`
- **Purpose:** Expected output for encrypted basic I/O test.
- **Important signals:** Full-image read/write/verify succeed; wrong password fails with unlock error; converted preallocated image compares identical.
- **Integration role:** Validates both functional crypto I/O and error-path clarity.
- **Risks/study notes:** Password error text may vary across crypto backends.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/189`
- **Purpose:** Tests encrypted backing-chain behavior (encrypted base + encrypted overlay with distinct secrets), including partial-cluster COW.
- **Important symbols/config:** `IMGSPECBASE`, `IMGSPEC` with `backing.encrypt.key-secret`, 1KiB partial write/read split.
- **Dependencies:** qcow2/file/Linux, working LUKS.
- **Integration role:** Ensures decryption/encryption layering works across backing chains and partial cluster updates preserve untouched data.
- **Risks/study notes:** Secret wiring is easy to misconfigure; this test asserts both head and tail cluster bytes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/189.out`
- **Purpose:** Reference output for encrypted backing test.
- **Important signals:** Base pattern `0xa` persists outside overwritten 1KiB region; overlay reads show `0xe` then `0xa`.
- **Integration role:** Confirms partial-cluster read-modify-write correctness with encryption.
- **Risks/study notes:** Relies on deterministic cluster behavior at 64KiB default.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/190`
- **Purpose:** Tests `qemu-img measure` on huge qcow2 (2T), with/without persistent bitmaps.
- **Important symbols/config:** Cluster sizes `64k`/`2M`, bitmap add (`512` granularity, `2M` granularity), expected bitmap-size arithmetic in shell.
- **Dependencies:** qcow2/file; excludes compat 0.10.
- **Integration role:** Capacity-planning regression for required/fully-allocated/bitmaps size estimation.
- **Risks/study notes:** Some outputs filesystem-dependent (`required size` munged to `SIZE` for one case).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/190.out`
- **Purpose:** Golden outputs for `measure` calculations.
- **Important signals:** Different required sizes by output format/cluster; bitmap size appears only where supported and matches computed expected totals.
- **Integration role:** Protects measure math and JSON/plain output parity.
- **Risks/study notes:** Large-number arithmetic correctness is core; tiny off-by-one bugs surface here.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/191`
- **Purpose:** Verifies commit when `top` has multiple parents (shared mid layer), ensuring parent pointers update correctly.
- **Important symbols/config:** Two setup variants (`-blockdev` graph and `-drive` graph), `block-commit base=... top=mid`, `query-named-block-nodes`.
- **Dependencies:** qcow2, file/fuse; excludes `data_file` imgopt.
- **Integration role:** Regression for graph rewrite correctness after commit in fan-out topologies.
- **Risks/study notes:** Compares both live graph and on-disk headers (`_img_info`) to catch stale backing links.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/191.out`
- **Purpose:** Expected event/log output for dual-parent commit test.
- **Important signals:** Job reaches `BLOCK_JOB_COMPLETED`; post-commit both `top` and sibling chain show backing file switched to base.
- **Integration role:** Confirms consistent metadata rewrite across all parents of committed node.
- **Risks/study notes:** Large QMP dumps are filtered for IDs/sizes; semantic link targets are what matter.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/192`
- **Purpose:** Tests runtime NBD export when VM launched with `-incoming defer` (non-shared storage migration use case).
- **Important symbols/config:** Monitor commands `nbd_server_start`, `nbd_server_add -w drive0`, machine requirement `pc`.
- **Dependencies:** generic format/file protocol, `common.qemu`.
- **Integration role:** Compatibility regression for libvirt-like migration preparation workflow.
- **Risks/study notes:** Short smoke test; does not exercise client I/O through export.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/192.out`
- **Purpose:** Golden monitor transcript for NBD export under `-incoming`.
- **Important signals:** Server start/add commands accepted; clean quit.
- **Integration role:** Ensures command path does not reject deferred incoming state.
- **Risks/study notes:** Limited assertion depth (acceptance only).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/194`
- **Purpose:** Python migration test for non-shared storage: destination NBD export + source `drive-mirror` + migration with dirty bitmap capability.
- **Important symbols/config:** `block-dirty-bitmap-add`, `drive-mirror` to `nbd+unix`, `migrate-set-capabilities` (`events`, `dirty-bitmaps`), postcopy trigger.
- **Dependencies:** `iotests` harness, Linux platforms, formats `qcow2/qed/raw`.
- **Integration role:** End-to-end orchestration of storage sync and VM migration while preserving bitmap state.
- **Risks/study notes:** Handles race in postcopy phase status (`postcopy-device/postcopy-active`) by filtering.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/194.out`
- **Purpose:** Expected output for non-shared migration orchestration.
- **Important signals:** `BLOCK_JOB_READY`, migration status progression to `completed`, graceful mirror cancel/completion, bitmaps equal on source/target.
- **Integration role:** Verifies combined migration+bitmap transfer behavior.
- **Risks/study notes:** Event order is partially timing-dependent but key milestones are enforced.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/195`
- **Purpose:** Tests `change-backing-file` QMP command for both read-only-opened backing node and writable top node.
- **Important symbols/config:** `change-backing-file` args: `device`, `image-node-name`, `backing-file=/dev/null`.
- **Dependencies:** qcow2, file/fuse.
- **Integration role:** Metadata-edit regression without full rebasing operations.
- **Risks/study notes:** Assumes command updates header even for RO-opened intermediate node in graph.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/195.out`
- **Purpose:** Golden output for backing-file mutation.
- **Important signals:** Both runs return success and `_img_info` shows `backing file: /dev/null`.
- **Integration role:** Confirms command effect is persisted on disk.
- **Risks/study notes:** No data-path verification after mutation.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/196`
- **Purpose:** Unit-style Python test ensuring unknown qcow2 `autoclear_features` bits are cleared after migration reopen (older-QEMU compatibility simulation).
- **Important symbols/config:** Direct file byte poke at offset `88`, two VMs with `exec:cat` migration channel.
- **Dependencies:** `iotests.QMPTestCase`, qcow2/file, no `compat` imgopt.
- **Integration role:** Protects qcow2 header sanitization during migration target startup.
- **Risks/study notes:** Hard-coded header offset couples test to qcow2 layout.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/196.out`
- **Purpose:** Minimal unittest result output.
- **Important signals:** `Ran 1 tests`, `OK`.
- **Integration role:** Indicates header-bit clearing assertion passed.
- **Risks/study notes:** No intermediate diagnostics if it fails.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/197`
- **Purpose:** Broad copy-on-read test for qcow2 wrapper over arbitrary backing, including huge reads, partial final cluster, and subcluster-aware behavior.
- **Important symbols/config:** `-C` copy-on-read, `blkdebug` injected `cor_write`, large 2GiB read, subcluster mode (`extended_l2=true`), map checks.
- **Dependencies:** generic formats/protocols but wrapper forced to qcow2; excludes `luks` and `streamOptimized`.
- **Integration role:** Regression for copy-on-read allocation boundaries and correctness under advanced qcow2 layouts.
- **Risks/study notes:** Memory-pressure skip path; many corner cases can be host-dependent without filters.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/197.out`
- **Purpose:** Expected output for copy-on-read scenarios.
- **Important signals:** Large reads succeed, read-only + copy-on-read rejected, map shows expected allocation spans, subcluster map grows from 2KiB slices to 8KiB contiguous after read.
- **Integration role:** Confirms allocation side-effects of reads are precise, not over-broad.
- **Risks/study notes:** Allocation map is key assertion, more than throughput lines.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/198`
- **Purpose:** Tests committing encrypted qcow2 overlay into encrypted base using separate secrets.
- **Important symbols/config:** `qemu-img commit --image-opts` with both secrets, post-commit verification reads and `qemu-img info` on base/layer.
- **Dependencies:** qcow2/file/Linux, working LUKS.
- **Integration role:** Crypto + commit interoperability regression.
- **Risks/study notes:** Validates data correctness and retention of encryption metadata structures.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/198.out`
- **Purpose:** Golden output for encrypted commit flow.
- **Important signals:** `Image committed.`, base now reads layer pattern `0x9`, both images report valid LUKS metadata.
- **Integration role:** Ensures commit updates payload while preserving format/encryption integrity.
- **Risks/study notes:** Metadata fields are partially filtered; structure must remain intact.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/200`
- **Purpose:** Stress race test: repeated `block-stream` + immediate `block-job-cancel` to catch coroutine crash (historical SIGSEGV bug).
- **Important symbols/config:** loop 500 iterations, QMP multiline command batch, `mismatch_only='y'`.
- **Dependencies:** qcow2/qed, file/fuse, `common.qemu`.
- **Integration role:** Stability/robustness guardrail for job cancellation races under load.
- **Risks/study notes:** Pass criterion is primarily “no crash / well-formed QMP”, not data correctness.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/200.out`
- **Purpose:** Expected smoke output for race test.
- **Important signals:** 500 iterations completed; test reaches `*** done`.
- **Integration role:** Confirms absence of fatal crash during stress loop.
- **Risks/study notes:** Silent on per-iteration semantics by design.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/201`
- **Purpose:** Tests `savevm/loadvm` on destination after migration with postcopy capability enabled.
- **Important symbols/config:** Similar dual-VM setup to 181; enables `postcopy-ram`; runs monitor `savevm state1` then `loadvm state1`.
- **Dependencies:** qcow2, generic proto, Linux; disallows some imgopts (`refcount_bits=1`, `data_file`).
- **Integration role:** Regression for internal snapshot path after migration with postcopy-related state.
- **Risks/study notes:** If postcopy unsupported, test `_notrun`; migration completion checked via `info migrate`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/201.out`
- **Purpose:** Expected transcript for migration + save/load.
- **Important signals:** `savevm` and `loadvm` accepted on destination; image check clean.
- **Integration role:** Confirms no latent postcopy flag state breaks snapshot ops.
- **Risks/study notes:** Lightweight output, relies on command success and final image check.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/202`
- **Purpose:** Regression for historical hang in multi-drive `transaction` snapshot when both drives share one IOThread.
- **Important symbols/config:** `object-add iothread`, `x-blockdev-set-iothread` for two nodes, QMP `transaction` with two `blockdev-snapshot-sync` actions.
- **Dependencies:** Python iotests, qcow2/Linux.
- **Integration role:** Concurrency safety test (formerly recursive AioContext lock issue).
- **Risks/study notes:** Success is transaction completion; no deep data verification.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/202.out`
- **Purpose:** Golden output showing all setup and transaction steps return success.
- **Important signals:** Every QMP call returns `{}`.
- **Integration role:** Detects regressions back to hangs/deadlocks.
- **Risks/study notes:** Silent failure modes would appear as timeout/hang, not richer output.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/203`
- **Purpose:** Similar to 202 but for migration with two drives on one IOThread, guarding old hang in source invalidate path.
- **Important symbols/config:** single VM, two `interface=none` drives, `x-blockdev-set-iothread force=True`, migration to `exec:cat >/dev/null`.
- **Dependencies:** Python iotests, qcow2/Linux.
- **Integration role:** Concurrency regression for migration code path under shared IOThread.
- **Risks/study notes:** Watches MIGRATION events until `completed`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/203.out`
- **Purpose:** Expected migration event sequence.
- **Important signals:** `setup -> active -> device -> completed`.
- **Integration role:** Ensures migration progresses fully without hang.
- **Risks/study notes:** Event timestamps filtered; ordering is key.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/204`
- **Purpose:** Tests unusual block geometry limits (alignment, max-transfer, write-zero/discard granularities) using `blkdebug`.
- **Important symbols/config:** `limits=` combinations, non-power-of-two 15M limits, `alloc/map` checks, layered image content verification.
- **Dependencies:** qcow2 file/fuse, compat>0.10.
- **Integration role:** Validates splitting/rounding behavior in block layer request handling.
- **Risks/study notes:** Complex expected data layout; high risk of subtle off-by-one/alignment regressions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/204.out`
- **Purpose:** Golden output for geometry corner cases.
- **Important signals:** All constrained I/O succeeds; `alloc` and `map` reflect expected allocated/not-allocated transitions; final read pattern matrix passes.
- **Integration role:** Strong oracle for alignment-sensitive data correctness.
- **Risks/study notes:** Large multi-region verification makes it valuable but brittle to semantic changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/205`
- **Purpose:** Python unittest suite for `nbd-server-remove` modes (`safe/default/hard`) with/without active clients.
- **Important symbols/config:** `QemuIoInteractive` for persistent client, helpers asserting connect/read outcomes and QMP errors.
- **Dependencies:** `supported_fmts=['raw']`, `supported_protocols=['nbd']`.
- **Integration role:** API behavior contract for export lifecycle and client-disconnect semantics.
- **Risks/study notes:** Error strings are exact-match asserted; protocol wording changes can break tests.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/205.out`
- **Purpose:** Unittest summary for NBD remove tests.
- **Important signals:** `Ran 7 tests`, `OK`.
- **Integration role:** Confirms all mode permutations behaved as expected.
- **Risks/study notes:** No per-case transcript; failures require rerun with verbosity.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/206`
- **Purpose:** Extensive `blockdev-create` matrix for qcow2+file, covering valid configs and many invalid parameter combinations.
- **Important symbols/config:** `blockdev-create` job lifecycle (`job-dismiss`), options for version/cluster/refcount/backing/encrypt, invalid-size edge cases.
- **Dependencies:** Python iotests, qcow2/file, LUKS available.
- **Integration role:** Primary QMP creation API validation for qcow2.
- **Risks/study notes:** Mixes synchronous QMP errors and async job failures; both must be handled correctly by callers.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/206.out`
- **Purpose:** Golden output for qcow2 create matrix.
- **Important signals:** Successful default/non-default/encrypted creations produce expected `img_info`; invalid inputs produce specific failure reasons.
- **Integration role:** Locks down user-facing diagnostics and option validation rules.
- **Risks/study notes:** Extremely comprehensive; changes in error text are likely to ripple.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/207`
- **Purpose:** Tests SSH protocol image creation and host-key-check modes (`none`, `known_hosts`, explicit hash types).
- **Important symbols/config:** `filter_hash`, key discovery via `ssh-keyscan`, md5/sha1/sha256 hash matching, invalid path/user negatives.
- **Dependencies:** Python iotests with ssh protocol, local SSH server/agent environment.
- **Integration role:** Verifies secure host-key policy enforcement in blockdev-create over SSH.
- **Risks/study notes:** Environment-dependent (host keys, auth setup); includes `_notrun` fallback if matching key cannot be found.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/207.out`
- **Purpose:** Expected output for SSH creation checks.
- **Important signals:** Correct hash mismatch failures, success on matching hashes, invalid path and auth failures.
- **Integration role:** Confirms both security checks and operational error propagation.
- **Risks/study notes:** Hashes filtered to keep output stable while asserting behavior.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/208`
- **Purpose:** Regression that runtime NBD server can be stopped cleanly after `blockdev-snapshot-sync`.
- **Important symbols/config:** Start VM, `nbd-server-start/add`, perform snapshot, `nbd-server-stop`.
- **Dependencies:** Python iotests, generic format.
- **Integration role:** Guards against crash/teardown bugs in export lifecycle after graph mutation.
- **Risks/study notes:** Functional smoke only, no client I/O assertions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/208.out`
- **Purpose:** Golden output for snapshot+NBD-stop sequence.
- **Important signals:** All commands return success.
- **Integration role:** Confirms no runtime crash/regression path.
- **Risks/study notes:** Minimal assertions beyond command acceptance.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/209`
- **Purpose:** Tests NBD `BLOCK_STATUS` extension by exporting qcow2 and querying map via raw NBD client view.
- **Important symbols/config:** `qemu_nbd -x exp`, `qemu-img map --output=json` on `nbd+unix` URI.
- **Dependencies:** Python iotests qcow2, NBD server path.
- **Integration role:** Ensures exported sparse/zero/data status is exposed correctly over NBD metadata.
- **Risks/study notes:** Depends on consistent status translation between qcow2 internals and NBD map.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/209.out`
- **Purpose:** Expected JSON map for BLOCK_STATUS.
- **Important signals:** First half `data=true` non-zero; second half `zero=true data=false` with offsets preserved.
- **Integration role:** Validates metadata correctness over network export.
- **Risks/study notes:** Small but precise structural oracle.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/210`
- **Purpose:** `blockdev-create` matrix for `luks` driver on file backend, including valid options, zero size, invalid sizes, and resize bounds.
- **Important symbols/config:** `key-secret`, crypto algorithm knobs, `block_resize` invalid-size probes.
- **Dependencies:** Python iotests, luks/file support.
- **Integration role:** API contract for standalone LUKS image creation and resize validation.
- **Risks/study notes:** Demonstrates QAPI integer-type boundary behavior (some oversized values rejected as type errors).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/210.out`
- **Purpose:** Golden output for LUKS create/resize matrix.
- **Important signals:** Successful default/non-default encrypted headers, invalid BlockdevRef, invalid-size failures, resize error messages.
- **Integration role:** Locks expected behavior for crypto image geometry handling.
- **Risks/study notes:** Header fields partially normalized (`XXX`) to avoid nondeterministic iteration counts/UUIDs.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/211`
- **Purpose:** `blockdev-create` tests for VDI format: defaults, metadata preallocation, limits, zero/max/invalid sizes.
- **Important symbols/config:** helper `blockdev_create` with notrun on memory pressure, map inspection after creation.
- **Dependencies:** Python iotests with `vdi`/file.
- **Integration role:** Validates VDI creator constraints and sparse vs metadata allocation effects.
- **Risks/study notes:** VDI bitmap allocation can be memory-heavy for huge images.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/211.out`
- **Purpose:** Golden output for VDI create matrix.
- **Important signals:** Successful creations with expected cluster size/map patterns; max size 512TiB accepted; oversized values rejected with explicit max.
- **Integration role:** Preserves VDI boundary checks and allocation behavior.
- **Risks/study notes:** Exact hex size limits are core regression targets.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/212`
- **Purpose:** `blockdev-create` tests for Parallels format: defaults, cluster-size variants, zero/max sizes, invalid sizes/cluster sizes.
- **Important symbols/config:** size boundary includes 4PiB max-ish value, multiple invalid cluster-size probes.
- **Dependencies:** Python iotests with `parallels`/file.
- **Integration role:** Ensures Parallels backend enforces geometry and size constraints via QMP jobs.
- **Risks/study notes:** Distinguishes misalignment errors vs “image too large for cluster size”.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/212.out`
- **Purpose:** Golden output for Parallels create matrix.
- **Important signals:** Valid create paths succeed; invalid size/cluster-size cases fail with specific diagnostics; max size accepted.
- **Integration role:** Regression oracle for Parallels option validation and limits.
- **Risks/study notes:** Error-class remains async job failure (`Job failed:`), important for client handling patterns.

