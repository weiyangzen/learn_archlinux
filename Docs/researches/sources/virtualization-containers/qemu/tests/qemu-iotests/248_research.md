# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/248

Source group: `group-036881-a66a38a4f329`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/244.out`
- **Purpose:** Golden output for iotest 244, validating qcow2 external data-file behavior, feature conflicts, block-status mapping, flush semantics, preallocation interactions, and `keep_data_file` policy checks.
- **Important symbols/config:** Exercises `data_file`, `data_file_raw=on/off`, `keep_data_file=on/off`, `preallocation` modes (`off/metadata/falloc/full`), QMP `blockdev-create`, and checks around `data-file` runtime options.
- **Dependencies:** Produced by test harness (`qemu-img`, `qemu-io`, QMP event stream, `qemu-img map`, `qemu-img compare`); relies on filtered placeholders (`TIMESTAMP`, `X ops`).
- **Integration role:** Regression oracle for many policy edges in external data-file support, including forbidden combinations and exact error messages.
- **Risks:** Brittle to wording/order changes in errors/events; broad scenario coverage means unrelated block-layer changes can invalidate this baseline.
- **Study notes:** Key invariants shown: external data file required when metadata says so; internal-data images reject `data-file`; compression/snapshots unsupported with this mode; flushing must reach data file; `keep_data_file` strictly constrained to visibility-safe preallocation modes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/245`
- **Purpose:** Python test suite for QMP `blockdev-reopen` across single nodes, backing chains, filter insertion/removal, graph rewrites, active jobs, and iothread constraints.
- **Important symbols/config:** `TestBlockdevReopen`, helpers `reopen()`, `reopenMultiple()`, `get_node()`, `check_node_graph()`, `run_qemu_io()`, `run_test_iothreads()`; `hd_opts()` constructs nested blockdev options; extensive assertions on exact QMP errors.
- **Dependencies:** `iotests` framework (`QMPTestCase`, VM orchestration), `qemu_img`, `qemu_io`, regex-based log parsing for qemu-io verification.
- **Integration role:** Core behavioral spec for reopen semantics: mutable vs immutable options, mandatory `backing` handling, cycle prevention, permission conflict detection, and interaction with stream/commit jobs.
- **Risks:** High sensitivity to precise error text and graph formatting; many driver-specific branches (`qcow2`, `blkverify`, `compress`, `quorum`, `throttle`) can fail under feature/config drift.
- **Study notes:** Good map of what reopen is allowed to change (`read-only`, cache flags, detect-zeroes/discard, certain child references) vs forbidden (`driver`, node-name, locked options, frozen links during jobs).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/245.out`
- **Purpose:** Expected unittest transcript for test 245.
- **Important symbols/config:** Shows `Ran 26 tests`, `OK`, plus representative `job-finalize`/`BLOCK_JOB_PENDING`/`BLOCK_JOB_COMPLETED` events for commit/stream paths.
- **Dependencies:** Python unittest runner output + QMP event filtering.
- **Integration role:** Confirms full suite pass and stable event choreography for selected async job cases.
- **Risks:** Event ordering/timing variations may cause flaky mismatches if async behavior changes.
- **Study notes:** Dots + event snippets indicate many tests are silent-success; only selected job transitions are intentionally surfaced.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/246`
- **Purpose:** Tests persistent dirty bitmap behavior across image resize (grow/shrink) and VM reboot cycles.
- **Important symbols/config:** `size=64G`; granularities `32K/64K(default)/128K`; `query_bitmaps()` helper; QMP commands: `block-dirty-bitmap-add/remove`, HMP `block_resize`.
- **Dependencies:** `iotests` context managers (`FilePath`, `VM`), `query-block` for bitmap state.
- **Integration role:** Verifies persistence semantics: transient bitmap disappears after reboot; persistent bitmaps survive and remain manageable after resize operations.
- **Risks:** Relies on ordering and exact bitmap metadata fields; HMP resize path could diverge from QMP-native behavior over time.
- **Study notes:** Sequence intentionally alternates add/remove around grow then shrink to catch metadata rewrite regressions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/246.out`
- **Purpose:** Golden output for bitmap persistence/resize test.
- **Important symbols/config:** Confirms transient bitmap present before shutdown but absent on next boot; persistent bitmaps retained with expected granularities and `count=0`.
- **Dependencies:** Filtered QMP output and pretty-printed bitmap lists.
- **Integration role:** Baseline proving bitmap catalog integrity through `block_resize` and power cycles.
- **Risks:** Any changed ordering of bitmap arrays may break strict output compare.
- **Study notes:** Final state shows only persistent bitmaps remain until explicit removal; cleanup validates empty bitmap list.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/247`
- **Purpose:** Shell test for block-commit with `auto-read-only=on` chain.
- **Important symbols/config:** Builds 5-layer backing chain (`format-4` down to `format-0`) with protocol/file nodes all `auto-read-only=on`, format nodes `read-only=on`; issues QMP `block-commit`.
- **Dependencies:** `common.rc`, `common.filter`, runtime sleep (longer under valgrind), direct QMP stdio launch.
- **Integration role:** Ensures commit job can run/complete when nodes auto-promote read-only/writeability as needed.
- **Risks:** Timing-based sleep heuristic may be fragile in slow environments.
- **Study notes:** Minimalist scenario focused on successful job lifecycle rather than data validation.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/247.out`
- **Purpose:** Expected output for auto-read-only commit scenario.
- **Important symbols/config:** Shows `JOB_STATUS_CHANGE` progression (`created`→`running`→`waiting`→`pending`→`concluded`→`null`) and `BLOCK_JOB_COMPLETED`.
- **Dependencies:** QMP filtering placeholders.
- **Integration role:** Confirms no permission/read-only failure during commit through deep chain.
- **Risks:** Event sequencing changes can invalidate output.
- **Study notes:** Presence of clean `BLOCK_JOB_COMPLETED` is the central pass signal.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/248`
- **Purpose:** Tests resuming a mirror job paused on ENOSPC by reopening target with larger effective size.
- **Important symbols/config:** Source/target 5 MiB qcow2; target wrapped with `raw` node limited by `size=2 MiB`; mirror uses `on_target_error='enospc'`; then `blockdev-reopen` removes size limit and `block-job-resume`.
- **Dependencies:** `iotests` VM/QMP events (`JOB_STATUS_CHANGE paused/running`), `filter_qmp_testfiles`.
- **Integration role:** Validates operational recovery flow: auto-pause due to space error, online node reconfiguration, successful resume.
- **Risks:** Event timeout windows (`3.0s`, `1.0s`) can be flaky.
- **Study notes:** Demonstrates practical use of reopen for live error remediation, not just static reconfiguration.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/248.out`
- **Purpose:** Golden command/response trace for ENOSPC pause-resume scenario.
- **Important symbols/config:** Successful `blockdev-add`, `blockdev-mirror`, `blockdev-reopen`, `block-job-resume` returns.
- **Dependencies:** Filtered filenames (`TEST_DIR/PID-target`).
- **Integration role:** Confirms control-plane steps execute without QMP errors.
- **Risks:** Does not display waited events in output, so correctness depends on hidden event assertions in test code.
- **Study notes:** Key assertion is that reopen-without-size succeeds before resume.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/249`
- **Purpose:** Ensures backing image read-only mode is restored after block-commit failure and success.
- **Important symbols/config:** Chain `base <- int <- active`; separate read-only drive `none0` points to base; write attempts via HMP `qemu-io` before/after commit operations.
- **Dependencies:** `common.rc/filter/qemu`, Linux-only, formats with `bdrv_change_backing_file`.
- **Integration role:** Regression protection for temporary permission elevation during commit.
- **Risks:** Depends on exact error text and asynchronous job status polling.
- **Study notes:** Uses invalid `filter-node-name` first to force failure path, then normal commit for success path; both must leave `none0` read-only.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/249.out`
- **Purpose:** Expected output verifying read-only invariants around commit.
- **Important symbols/config:** Repeated `"Block node is read-only"` responses on write attempts (before, after failed commit, after successful commit).
- **Dependencies:** Filtered timestamps/events.
- **Integration role:** Confirms permission cleanup on both error and normal completion.
- **Risks:** String formatting (`rn`) is escaped artifact-sensitive.
- **Study notes:** Critical signal is unchanged read-only behavior across all three probes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/250`
- **Purpose:** Regression test for qcow2 shrink path handling large discard ranges (>2 GiB) without truncation/overflow.
- **Important symbols/config:** 2100 MiB image, `cluster_size=1M`, `preallocation=metadata`; crafted writes/discards near start/end; `qemu-img resize --shrink 5M`; disk usage delta check.
- **Dependencies:** `common.rc/filter`, Linux, raw disk usage helpers.
- **Integration role:** Guards `qcow2_process_discards` integer-overflow edge when shrinking.
- **Risks:** Heuristic validation via disk usage/map patterns may miss subtle metadata corruption.
- **Study notes:** “Swapped first/last chunks” setup is deliberate to block trivial truncate path and force discard processing.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/250.out`
- **Purpose:** Golden output for large-discard shrink behavior.
- **Important symbols/config:** Map shows start data mapped near file end pre-shrink, resize succeeds, `Disk usage delta: 15728640`.
- **Dependencies:** Filtered perf fields.
- **Integration role:** Confirms shrink processed enough clusters to reclaim space in overflow-sensitive path.
- **Risks:** Delta value can be FS/allocation-strategy sensitive across environments.
- **Study notes:** Successful pass hinges on nonzero expected reclamation and no I/O errors.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/251`
- **Purpose:** Tests `qemu-img convert --salvage` behavior under injected block-status/read I/O failures.
- **Important symbols/config:** Builds `blkdebug` JSON image with `inject-error` entries for `block-status` and `read`; offset anonymization via `_filter_offsets`; post-convert fixes failed-read sectors to zero then compares images.
- **Dependencies:** `common.rc/filter/qemu`, Linux, format restrictions (`no streamOptimized`, excludes VDI/VHDX in some mode).
- **Integration role:** Specifies salvage semantics: unreadable status treated conservatively as data; unreadable reads become zeroed output while conversion continues.
- **Risks:** Complex format/protocol gating; JSON-string assembly in shell can be brittle.
- **Study notes:** Shared failing offset between status/read paths intentionally verifies warning disambiguation and mixed failure handling.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/251.out`
- **Purpose:** Expected warnings and final comparison for salvage convert.
- **Important symbols/config:** Multiple `warning: error while reading...`; subsequent zero writes to failed sectors; final `Images are identical`.
- **Dependencies:** Offset token filtering (`status_fail_offset_n`, `read_fail_offset_n`).
- **Integration role:** Demonstrates recoverable conversion with deterministic degraded-data policy.
- **Risks:** Warning order may shift if read scheduling changes.
- **Study notes:** Final identity check is against modified original (failed sectors zeroed), not pristine source.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/252`
- **Purpose:** Tests `qemu-img rebase` behavior requiring zero-cluster support.
- **Important symbols/config:** qcow2 v3 only (`compat=0.10` excluded), `CLUSTER_SIZE=65536`; scenario with overlay and new backing where some regions match zeros/data patterns.
- **Dependencies:** `common.pattern` plus map/read verification helpers.
- **Integration role:** Ensures rebasing to new backing preserves data correctness and marks zero/unallocated regions correctly.
- **Risks:** Allocation-state assertions are format-detail sensitive (zero cluster vs unallocated depth).
- **Study notes:** Distinguishes cluster 4 as explicit zero cluster and cluster 5 as backing depth=1 after rebase.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/252.out`
- **Purpose:** Golden output for zero-cluster-aware rebase.
- **Important symbols/config:** Pre/post `qemu-img map` JSON shows transition from unallocated-zero region to split zero-cluster plus backing-depth region.
- **Dependencies:** Filtered offset placeholders.
- **Integration role:** Baseline for metadata-level correctness beyond simple read checks.
- **Risks:** Map coalescing behavior changes could alter segment boundaries.
- **Study notes:** Read checks stay identical before/after rebase, isolating assertion to allocation metadata changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/253`
- **Purpose:** O_DIRECT variant of unaligned raw-image mapping test (derived from test 221).
- **Important symbols/config:** Raw file size `1MiB-1`; maps with `cache.direct=on`; truncation and aligned write near end (`offset=1MiB-64KiB`) to probe sector-aligned allocation effects.
- **Dependencies:** Linux, raw format, required cache modes (`none/directsync`), disk usage helpers.
- **Integration role:** Protects block-map correctness for non-sector-aligned file lengths under direct I/O.
- **Risks:** Physical sector-size differences can affect exact map segmentation.
- **Study notes:** Comments explain expected divergence from test 221 because O_DIRECT writes whole physical sectors.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/253.out`
- **Purpose:** Golden map output for unaligned raw + O_DIRECT path.
- **Important symbols/config:** Initial 4KiB data + zero remainder; post-write new 64KiB data extent near end; same map after truncate reset.
- **Dependencies:** Map output normalization.
- **Integration role:** Confirms predictable extent layout despite odd EOF size.
- **Risks:** Filesystem/kernel direct-I/O behavior can shift small leading extent behavior.
- **Study notes:** Presence of persistent first 4KiB data extent is an observed invariant here.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/254`
- **Purpose:** Tests external snapshot transaction combined with bitmap copy and move semantics.
- **Important symbols/config:** Starts with `bitmap0` (non-persistent), `bitmap1/2` (persistent); transaction includes `blockdev-snapshot-sync`, bitmap add/merge on `snap`, and removal of `bitmap2` from `base`.
- **Dependencies:** `iotests` QMP transaction support and query-block introspection.
- **Integration role:** Verifies atomic migration/copy rules for dirty bitmaps during snapshot pivot.
- **Risks:** Transaction action ordering is critical; any bitmap persistence semantic changes may break expectations.
- **Study notes:** Designed to distinguish “copy persistent and keep original” (`bitmap1`) from “move persistent and remove original” (`bitmap2`).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/254.out`
- **Purpose:** Expected transaction trace and post-state for bitmap copy/move test.
- **Important symbols/config:** `snap` contains all three bitmaps with `count=524288`; backing image retains only persistent `bitmap1`.
- **Dependencies:** Filtered snapshot file path tokens.
- **Integration role:** Captures correctness of bitmap placement across top/backing after atomic snapshot transaction.
- **Risks:** Bitmap list order can vary; strict baseline may be sensitive.
- **Study notes:** Output clearly proves `bitmap2` was moved (present on snap, absent in backing metadata).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/255`
- **Purpose:** Stresses graph modifications by commit/mirror jobs while requests are active or cancellation is in flight.
- **Important symbols/config:** Scenario 1 uses throttled backing chain and background `aio_read` during `block-commit` finalize; Scenario 2 cancels `blockdev-mirror` then quits VM.
- **Dependencies:** `iotests` VM/job helpers (`run_job`, `pre_finalize` callback), throttle-group object.
- **Integration role:** Concurrency regression test for job finalization/cancellation safety with active I/O and shutdown.
- **Risks:** Timing/concurrency sensitive; failures may be intermittent and environment-dependent.
- **Study notes:** No deep data verification; goal is stable control flow and absence of crashes/assertions/deadlocks.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/255.out`
- **Purpose:** Golden transcript for concurrency job test.
- **Important symbols/config:** Shows successful commit finalize/completion under background reads; mirror cancel followed by quit returns cleanly.
- **Dependencies:** Filtered event timestamps.
- **Integration role:** Evidence that both stress scenarios complete without protocol errors.
- **Risks:** Missing explicit integrity checks means silent data issues would not be caught here.
- **Study notes:** Primary pass criterion is orderly QMP lifecycle under stressed sequencing.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/256`
- **Purpose:** Tests full and incremental backup transactions across separate iothread contexts.
- **Important symbols/config:** Two source drives on different virtio-scsi+iothreads; helper `create_target()` uses `blockdev-create` + `blockdev-add`; transaction includes bitmap creation and simultaneous `blockdev-backup` jobs.
- **Dependencies:** `iotests.verify_virtio_scsi_pci_or_ccw`, QMP job APIs, multi-device VM config.
- **Integration role:** Validates that cross-context backup orchestration and bitmap-driven incrementals work without context conflicts.
- **Risks:** Assumes no intervening writes between full and incremental, so incremental jobs completing with `len=0` is expected but narrow.
- **Study notes:** Good reference for target provisioning workflow entirely through QMP graph operations.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/256.out`
- **Purpose:** Expected output for cross-iothread full/incremental backup test.
- **Important symbols/config:** Full backups `j0/j1` complete with 64MiB length; incremental `j2/j3` complete with `len=0`.
- **Dependencies:** Job-dismiss traces from `blockdev-create` helper jobs.
- **Integration role:** Confirms multi-job transactions succeed and incremental bitmaps are clean.
- **Risks:** Event interleaving/order can vary with scheduler load.
- **Study notes:** Repeated `{}` outputs come from helper command returns, not silent failures.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/257`
- **Purpose:** Comprehensive bitmap-sync backup semantics test (`never`, `on-success`, `always`) across sync modes (`bitmap`, `full`, `top`), with simulated and intermediate failures plus API misuse cases.
- **Important symbols/config:** Core classes `Pattern`, `PatternGroup`, `EmulatedBitmap`, `Drive`; helpers `blockdev_backup*`, `perform_writes()`, `compare_images()`; uses `filter_node_name='backup-top'`, `x_perf.max-workers=1`, optional `blkdebug` fault injection.
- **Dependencies:** `iotests` VM/QMP/job framework, `qemu-img compare/rebase`, deterministic write pattern batches (`GROUPS`) to model dirty bit evolution.
- **Integration role:** Acts as functional spec for how bitmap counts/state should evolve after success, cancel, mid-copy error, and how API should reject invalid `sync`/`bitmap`/`bitmap_mode` combinations.
- **Risks:** High complexity and long runtime; sensitive to job timing and bitmap accounting internals; many assertions are behavioral and can fail from subtle implementation changes.
- **Study notes:** Most valuable artifact here is the emulated-bitmap model, which explicitly encodes expected dirty-bit transitions for each policy/failure mode.

