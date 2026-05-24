# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migrate-bitmaps-postcopy-test.out

Source group: `group-036887-9959da3288db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/backing-file-invalidation`
- **Purpose:** Regression test for migration + backing-chain filename stability when `bdrv_invalidate_cache()` re-reads backing strings (notably qcow2/qed).
- **Important symbols/config:** `TestPostMigrateFilename`, `imgs[0..3]`, `mig_sock`, `blockdev` node `node0`; compares `pre_mig_filename` vs `post_mig_filename`.
- **Dependencies/integration:** Uses `iotests.VM`, QMP migrate/events, `blockdev-snapshot-sync`, `qemu_img_info(--backing-chain)`.
- **Risks/study notes:** Subtle filename normalization (`json:` vs simplified path) can flip `bdrv_backing_overridden()` and affect later overlay creation semantics.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/backing-file-invalidation.out`
- **Purpose:** Golden output for one passing migration regression test.
- **Integration signal:** `Ran 1 tests / OK`.
- **Risk:** Detects behavior regressions only through assertion failures, not verbose state dumps.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/backup-discard-source`
- **Purpose:** Validates `blockdev-backup discard_source=True` interaction with copy-before-write (CBW) temp storage.
- **Important symbols/config:** Nodes `cbw`, `temp`, `access`, bitmap `bitmap0`; tests `test_discard_written` and `test_discard_cbw`.
- **Dependencies/integration:** Uses `copy-before-write` + `snapshot-access` filters, dirty bitmap counts from `query-named-block-nodes`.
- **Risks/study notes:** Teardown asserts read failure on discarded region and sparse map state; failures can cascade if job completion/event timing changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/backup-discard-source.out`
- **Purpose:** Golden output for two passing discard-source scenarios.
- **Integration signal:** `Ran 2 tests / OK`.
- **Risk:** No detailed trace; root-cause requires rerun with debug.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/block-status-cache`
- **Purpose:** Reproduces/fixes cache contamination when `want_zero=false` block-status queries are cached and later corrupt `want_zero=true` results.
- **Important symbols/config:** NBD server with `--allocation-depth`, repeated map on `x-dirty-bitmap=qemu:allocation-depth`.
- **Dependencies/integration:** `qemu_nbd`, `qemu_img_map`, protocol-layer block-status cache behavior.
- **Risks/study notes:** Test relies on cache evolution order; comments explain why two contamination passes are needed.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/block-status-cache.out`
- **Purpose:** Golden pass for one cache-consistency test.
- **Integration signal:** `Ran 1 tests / OK`.
- **Risk:** Doesn’t show map diffs unless failure path triggers prints.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/commit-zero-blocks`
- **Purpose:** Ensures live `block-commit` propagates discard/zero semantics from intermediate layer to base.
- **Important symbols/config:** 3-image chain (`base`, `mid`, top), `qemu_comm_method="qmp"`, `block-commit` with explicit `top`/`base`.
- **Dependencies/integration:** Shell iotest harness (`common.rc/qemu/filter`), qemu-io writes/discards, `qemu-img map`.
- **Risks/study notes:** Validates logical map layout post-commit; strong regression guard for zero/discard handling in commit path.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/commit-zero-blocks.out`
- **Purpose:** Golden transcript proving mid-layer discarded extent becomes zero extent in base after commit.
- **Key signal:** Base map changes from data 128KiB chunk to split zero+data.
- **Risk:** Event order/status strings may be brittle across job framework changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/copy-before-write`
- **Purpose:** Exercises CBW error/timeout policies (`break-snapshot`, `break-guest-write`) including forwarding from `blockdev-backup`.
- **Important symbols/config:** `do_cbw_error`, `do_cbw_error_via_blockdev_backup`, `do_cbw_timeout`; `blkdebug` injected `write_aio errno=5`; `cbw-timeout=1`.
- **Dependencies/integration:** QMP/HMP mix, `snapshot-access`, throttle group for timeout path.
- **Risks/study notes:** Output normalization for OS-specific timeout messages; policy default expectations are explicitly asserted.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/copy-before-write.out`
- **Purpose:** Golden pass for 7 CBW policy tests.
- **Integration signal:** `Ran 7 tests / OK`.
- **Risk:** Minimal trace hides which subcase failed without rerun.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/detect-zeroes-registered-buf`
- **Purpose:** Regression for detect-zeroes=unmap with registered buffers (`write -r`) not failing unexpectedly.
- **Important symbols/config:** `IMGSPEC="$TEST_IMG,discard=unmap,detect-zeroes=unmap"`.
- **Dependencies/integration:** Shell harness + `qemu-io --image-opts`.
- **Risks/study notes:** Very focused smoke test (single write); good sentinel but narrow coverage.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/detect-zeroes-registered-buf.out`
- **Purpose:** Golden output confirming successful 4K registered-buffer zero write.
- **Risk:** Only verifies no failure, not postcondition map/layout.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/export-incoming-iothread`
- **Purpose:** Regression for issue #945: `block-export-add` over iothreaded node during `-incoming defer`.
- **Important symbols/config:** `node0`, `iothr0`, NBD unix socket, incoming mode `defer`.
- **Dependencies/integration:** VM object/iothread/blockdev setup, nbd-server-start + block-export-add.
- **Risks/study notes:** Assertion-centric (should not crash/assert); weak on functional data-plane checks.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/export-incoming-iothread.out`
- **Purpose:** Golden pass for single regression assertion.
- **Integration signal:** `Ran 1 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/file-io-error`
- **Purpose:** Reproduces file-posix I/O error path to guard against catastrophic crash/div-by-zero on missing zone metadata.
- **Important symbols/config:** `blkdebug` + `null-co`, FUSE export mountpoint file, `qemu-io -f file` write expected to fail gracefully.
- **Dependencies/integration:** Requires `blkdebug`, `null-co`, optional FUSE support detection.
- **Risks/study notes:** Environment-sensitive (FUSE config/support); explicitly handles no-FUSE skip path.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/file-io-error.out`
- **Purpose:** Golden transcript showing graceful `Input/output error` and clean export teardown.
- **Risk:** FUSE behavior differences may alter text around mount options.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/fuse-allow-other`
- **Purpose:** Verifies FUSE export `allow-other` modes (`off/on/auto`) and resulting permission visibility to another user.
- **Important symbols/config:** Helper `fuse_export_add`, `run_permission_test`, sudo as `nobody`, export mountpoint chmod/stat checks.
- **Dependencies/integration:** QMP FUSE export, host sudo/fuse policy (`user_allow_other`).
- **Risks/study notes:** Highly host-config dependent; test self-skips when prerequisites unavailable.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/fuse-allow-other.out`
- **Purpose:** Golden behavioral matrix: `off` denies group/other access; `on/auto` permit broader visibility.
- **Risk:** Permission bits and errno strings can vary by distro/kernel/FUSE version.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/graph-changes-while-io`
- **Purpose:** Stress graph mutation while concurrent I/O runs on same backend/iothread.
- **Important symbols/config:** `QemuStorageDaemon`, background `qemu-img bench`, tests for `blockdev-add/del`, `block-commit` cancel loop, lower-snapshot removal sequencing.
- **Dependencies/integration:** NBD export from QSD, job state polling via `JOB_STATUS_CHANGE`.
- **Risks/study notes:** Concurrency/timing-heavy; may be flaky under slow/loaded environments.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/graph-changes-while-io.out`
- **Purpose:** Golden pass for 3 concurrent graph-change stress cases.
- **Integration signal:** `Ran 3 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/image-fleecing`
- **Purpose:** End-to-end fleecing workflow validation (pull over NBD and push backup), across backup(sync=none) and CBW-based designs.
- **Important symbols/config:** Pattern sets (`patterns/overwrite/zeroes/remainder`), `do_test()` switches: `use_cbw`, `use_snapshot_access_filter`, `bitmap`, `push_backup`.
- **Dependencies/integration:** blockdev graph rewire (`qom-set` drive swap), NBD export, block jobs, optional bitmap-aware behavior.
- **Risks/study notes:** Complex orchestration with many modes; strong coverage but harder failure triage.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/image-fleecing.out`
- **Purpose:** Detailed golden transcript for five fleecing modes.
- **Key signal:** Snapshot view remains stable while base receives overwrites; push-backup path reaches `BLOCK_JOB_COMPLETED`.
- **Risk:** Large output surface; brittle to formatting/event timing changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/inactive-node-nbd`
- **Purpose:** Behavioral matrix for inactive block nodes with NBD exports, graph constraints, and block jobs.
- **Important symbols/config:** `allow-inactive` export flag, `blockdev-set-active`, helper `node_is_active()`, extensive QMP scenarios.
- **Dependencies/integration:** VM paused boot state, multiple nodes/snapshots/targets, interactive NBD `QemuIoInteractive`.
- **Risks/study notes:** Canonical spec-like test for active/inactive permissions; broad but sensitive to error text exactness.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/inactive-node-nbd.out`
- **Purpose:** Golden transcript documenting expected successes/failures for inactive-node operations.
- **Key signals:** Correct `Operation not permitted`/permission errors; read-only export behavior on inactive nodes.
- **Risk:** Error strings are part of assertions; wording changes can require filter updates.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-commit-active`
- **Purpose:** Ensures active commit completes under shared iothread while unrelated background mirror I/O runs.
- **Important symbols/config:** `iothread0`, throttled mirror target via `throttle-group`, job IDs `job0`/`job1`.
- **Dependencies/integration:** virtio-scsi/iothread setup, `vm.run_job(wait=5)`.
- **Risks/study notes:** Timeout-based deadlock detection; catches lock/drain ordering regressions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-commit-active.out`
- **Purpose:** Golden transcript shows commit reaches READY/COMPLETED without timeout.
- **Risk:** Event ordering may shift with job framework updates.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-create`
- **Purpose:** Tests `blockdev-create` on a node used through iothreaded guest path after reopen from RO to RW.
- **Important symbols/config:** `blockdev-reopen` then `blockdev-create` job `job0`.
- **Dependencies/integration:** virtio-scsi+iothread, share-rw drive.
- **Risks/study notes:** Another deadlock/timeout sentinel around control-plane ops on iothread-attached nodes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-create.out`
- **Purpose:** Golden QMP success path for reopen/create and job dismiss.
- **Integration signal:** no timeout/errors.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-nbd-export`
- **Purpose:** Regression/stability test for NBD export across repeated resets with iothreaded virtio-blk.
- **Important symbols/config:** loop of `system_reset` x10 while external `qemu-io` client is connected.
- **Dependencies/integration:** direct `qemu.machine.QEMUMachine`, NBD server/export, `query-status`.
- **Risks/study notes:** Checks liveness rather than data integrity; useful for crash/hang detection.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-nbd-export.out`
- **Purpose:** Golden output showing repeated resets all return success and VM remains running.
- **Risk:** Does not validate ongoing I/O correctness post-reset.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-resize`
- **Purpose:** Validates `block_resize` works on image attached via separate iothread.
- **Important symbols/config:** QMP over stdio; resize to `134217728` on node `img`.
- **Dependencies/integration:** shell harness + virtio-scsi-pci requirement.
- **Risks/study notes:** Minimal functional check with post `_img_info`; good regression pin.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-resize.out`
- **Purpose:** Golden transcript confirms resize success and final virtual size 128 MiB.
- **Risk:** Simple smoke test; no concurrent I/O coverage.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-stream`
- **Purpose:** Runs two simultaneous `block-stream` jobs on disks sharing one iothread.
- **Important symbols/config:** jobs `job0/job1`, polling `JOB_STATUS_CHANGE` until both reach `null`.
- **Dependencies/integration:** qcow2 base+overlay pairs, virtio-scsi+iothread.
- **Risks/study notes:** Concurrency watchdog for job/event progress under shared thread contention.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iothreads-stream.out`
- **Purpose:** Golden start transcript for dual stream jobs.
- **Risk:** Output is sparse; completion proven by harness logic, not explicit in golden text.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iov-padding`
- **Purpose:** Verifies alignment padding logic with large vectored guest I/O (`writev/readv`) against aligned backend.
- **Important symbols/config:** `blkdebug,align=4096`; 4 offset/tail alignment combinations; 1024-element vectors.
- **Dependencies/integration:** qemu-io with `--image-opts`.
- **Risks/study notes:** Good edge coverage for head/tail misalignment; may expose subtle iovec splitting bugs.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/iov-padding.out`
- **Purpose:** Golden data-path verification for all alignment combinations.
- **Key signal:** Reads of patterns 1/2 and untouched regions succeed.
- **Risk:** Throughput numbers filtered, so only functional shape remains.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/loop-create-file`
- **Purpose:** Regression for `qemu-img create` on 4K-sector loop device (issue #3127).
- **Important symbols/config:** `sudo losetup --sector-size 4096`, then `qemu-img create -f raw $loopdev`.
- **Dependencies/integration:** Linux-only + passwordless sudo.
- **Risks/study notes:** Host privilege dependent; primarily CLI path check.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/loop-create-file.out`
- **Purpose:** Golden output proving formatting succeeds on loop device.
- **Risk:** Device naming normalized; depends on losetup availability.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/luks-detached-header`
- **Purpose:** Tests LUKS detached header creation/open/I/O with raw and qcow2 payload variants.
- **Important symbols/config:** JSON image-opts `detached_header_raw_img/qcow2_img`, secret `sec0`, `iter-time`, `preallocation=full`.
- **Dependencies/integration:** QMP `blockdev_create/add`, `qemu-img create/info`, HMP `qemu-io` pattern checks.
- **Risks/study notes:** Secret/key plumbing and detached metadata paths are easy regression points; teardown scans logs for verification failures.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/luks-detached-header.out`
- **Purpose:** Golden pass for creation + runtime I/O tests.
- **Integration signal:** `Ran 2 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migrate-bitmaps-postcopy-test`
- **Purpose:** Validates persistent dirty bitmap semantics across postcopy migration, including success and failure scenarios.
- **Important symbols/config:** `nb_bitmaps=15`, `granularity=512`, discard sets, debug SHA256 via `x-debug-block-dirty-bitmap-sha256`.
- **Dependencies/integration:** source/destination VMs over FIFO migration channel; migration capabilities `dirty-bitmaps` + `events`.
- **Risks/study notes:** Strong semantic checks (downtime ratio, bitmap presence, persistence after restart, in-flight removal rejection); timing-sensitive.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migrate-bitmaps-postcopy-test.out`
- **Purpose:** Golden pass for 3 postcopy bitmap migration scenarios.
- **Integration signal:** `Ran 3 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migrate-bitmaps-test`
- **Purpose:** Exhaustive combinatorial tests for bitmap migration across online/offline, persistent/non-persistent, shared/non-shared, pre-shutdown, and source-resume cases.
- **Important symbols/config:** dynamic test injection (`inject_test_case`), bitmap SHA checks, migration caps toggles.
- **Dependencies/integration:** dual VM migration with file/fifo transport; additional backing-chain bitmap continuity test class.
- **Risks/study notes:** High coverage core test for bitmap migration contract; failures may be matrix-specific and need case-name decoding.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migrate-bitmaps-test.out`
- **Purpose:** Golden summary for 37 generated test cases.
- **Integration signal:** `Ran 37 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migrate-during-backup`
- **Purpose:** Confirms migration fails safely when attempted while paused backup job exists, and backup can continue (no crash).
- **Important symbols/config:** `blockdev-backup` with throttled perf settings, `job-pause/resume`, migration event status asserted `failed`.
- **Dependencies/integration:** single VM, file-based migration sink.
- **Risks/study notes:** Negative test by design; also guards against post-failure instability.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migrate-during-backup.out`
- **Purpose:** Golden pass for one negative migration scenario.
- **Integration signal:** `Ran 1 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migration-permissions`
- **Purpose:** Ensures image lock/WRITE permission semantics survive VM migration for virtio-blk non-`share-rw`.
- **Important symbols/config:** pre/post `qemu-io` external open must fail with “Is another process using the image”.
- **Dependencies/integration:** two VMs sharing same raw file; unix socket migration.
- **Risks/study notes:** Regression guard on BlockBackend permission handoff at migration boundary.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/migration-permissions.out`
- **Purpose:** Golden pass for permission continuity assertion.
- **Integration signal:** `Ran 1 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/mirror-change-copy-mode`
- **Purpose:** Tests runtime mirror mode transition from `background` to `write-blocking` (active syncing) under load.
- **Important symbols/config:** throttled target via QSD/NBD; `block-job-change copy_mode=write-blocking`; checks `actively-synced`.
- **Dependencies/integration:** VM source + storage-daemon target export; qtest `clock_step`.
- **Risks/study notes:** Concurrency and timing heavy; validates mode switch enforces synchronous write propagation.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/mirror-change-copy-mode.out`
- **Purpose:** Golden pass for mirror copy-mode transition scenario.
- **Integration signal:** `Ran 1 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/mirror-ready-cancel-error`
- **Purpose:** Defines behavior when mirror is canceled in READY state and flush errors occur afterward.
- **Important symbols/config:** `blkdebug` state machine on `flush_to_disk`, transient (`once=True`) vs persistent errors.
- **Dependencies/integration:** `blockdev-mirror` + `block-job-cancel/resume/force`.
- **Risks/study notes:** Subtle job-state correctness test (`standby` recovery vs forced cancel).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/mirror-ready-cancel-error.out`
- **Purpose:** Golden pass for transient and persistent error paths.
- **Integration signal:** `Ran 2 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/mirror-sparse`
- **Purpose:** Matrix test for destination sparsity in `blockdev-mirror` to raw files across creation preallocation and discard/detect-zeroes settings.
- **Important symbols/config:** `do_test(creation, discard, zeroes, expected)`, disk-usage heuristic (`sparse/full`).
- **Dependencies/integration:** QMP `blockdev-create/add/mirror`, `qemu-img compare`, Linux O_DIRECT + disk usage prerequisites.
- **Risks/study notes:** Filesystem allocation fuzz handled with thresholds; robust to minor FS accounting variance.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/mirror-sparse.out`
- **Purpose:** Golden transcript for all 9 combinations.
- **Key signal:** Expected sparse/full classification matches each config.
- **Risk:** Allocation thresholds may still vary on unusual filesystems.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/mirror-top-perms`
- **Purpose:** Regression for mirror-top permission handling to prevent external process from stealing source locks during mirror.
- **Important symbols/config:** start mirror to `null-co`, launch second VM on same file with `share-rw=on` should fail.
- **Dependencies/integration:** raw format chosen to isolate BlockBackend perms.
- **Risks/study notes:** Prevents crash-on-cancel caused by lost permission ownership.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/mirror-top-perms.out`
- **Purpose:** Golden pass for single permission regression.
- **Integration signal:** `Ran 1 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-in-qcow2-chain`
- **Purpose:** Ensures QEMU can host NBD export and consume NBD client simultaneously in qcow2 backing chains (explicit + implicit client).
- **Important symbols/config:** exports `base`, `client`, `wrap`; wrapper qcow2 backing URL `nbd+unix:///base?...`.
- **Dependencies/integration:** common.nbd/common.qemu helpers; `qemu-nbd --list`.
- **Risks/study notes:** Good integration test for nested server/client graph interactions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-in-qcow2-chain.out`
- **Purpose:** Golden transcript showing all three exports available and queryable.
- **Risk:** Export flags/context list can evolve with NBD feature changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-multiconn`
- **Purpose:** Verifies NBD multi-conn advertisement behavior and practical coherence with parallel writable clients.
- **Important symbols/config:** server `max-connections` toggles `can_multi_conn()`, parallel `pwrite/flush/pread`.
- **Dependencies/integration:** Python `libnbd` bindings; qcow2 node export.
- **Risks/study notes:** Optional dependency (`ImportError` skip); strongest functional check is cross-client write visibility.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-multiconn.out`
- **Purpose:** Golden pass for 3 multi-conn tests.
- **Integration signal:** `Ran 3 tests / OK`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-qemu-allocation`
- **Purpose:** Tests `qemu-nbd -A` exposure of `qemu:allocation-depth` and client-side interpretation via `x-dirty-bitmap`.
- **Important symbols/config:** overlay chain with mixed allocations; maps normal vs allocation-depth context.
- **Dependencies/integration:** qemu-img map, common.nbd unix server helpers.
- **Risks/study notes:** Documents intentionally lossy depth mapping in qemu-img’s `x-dirty-bitmap` path.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-qemu-allocation.out`
- **Purpose:** Golden output shows export metadata contexts and map differences with/without allocation-depth context.
- **Risk:** Context flags and map segmentation may vary with driver implementation tweaks.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-reconnect-on-open`
- **Purpose:** Validates NBD open-timeout reconnect behavior when server appears late or never appears.
- **Important symbols/config:** `create_args(open_timeout)`, checks elapsed wall time bounds.
- **Dependencies/integration:** `qemu_io_popen`, `qemu_nbd`, timing via `time.time()`.
- **Risks/study notes:** Timing thresholds include 0.2s slack; can still be noisy on overloaded CI.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-reconnect-on-open.out`
- **Purpose:** Golden output confirms delayed success for timeout=5 case and bounded failure for timeout 0/1.
- **Risk:** Wall-clock timing in logs can be environment-sensitive.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-tls-iothread`
- **Purpose:** Integration test of NBD over TLS with iothreaded devices, used in storage migration-like mirror flow.
- **Important symbols/config:** dynamic free TCP port, x509 CA/server/client creds, source mirror to TLS NBD target.
- **Dependencies/integration:** `common.tls`, `common.nbd`, two QEMU instances, `blockdev-mirror` readiness.
- **Risks/study notes:** Network/TLS environment complexity; port race acknowledged in helper comments.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/nbd-tls-iothread.out`
- **Purpose:** Golden transcript for TLS setup and successful mirror job reaching `ready`.
- **Risk:** Cert generation/tool output and timing can differ across environments.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/parallels-checks`
- **Purpose:** Corruption/repair test suite for parallels image checker (`qemu-img check -r all`) across out-of-image BAT, leaks, duplicate BAT entries, bad `data_off`.
- **Important symbols/config:** direct header/BAT pokes via offsets, cluster math from header fields.
- **Dependencies/integration:** Linux-only; uses low-level helper tools (`peek_file_le`, `poke_file`, fallocate).
- **Risks/study notes:** Strong format-consistency regression set including self-cure paths during normal read.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/parallels-checks.out`
- **Purpose:** Golden transcript shows each corruption is detected/repaired and data remains readable.
- **Key signal:** explicit repair messages (`duplicate offset`, `data_off incorrect`, leaked clusters).
- **Risk:** Repair phrasing may change across checker revisions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/parallels-read-bitmap`
- **Purpose:** Validates reading a Parallels dirty bitmap through NBD metadata context.
- **Important symbols/config:** sample image `parallels-with-bitmap`, bitmap UUID, `x-dirty-bitmap=qemu:dirty-bitmap:<uuid>`.
- **Dependencies/integration:** `qemu_nbd_popen --bitmap`, `qemu_img_map`.
- **Risks/study notes:** Uses archived fixture image; depends on stable sample contents.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/parallels-read-bitmap.out`
- **Purpose:** Golden output listing expected dirty cluster ranges.
- **Risk:** Cluster-size assumption (64K) is integral to assertions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qcow2-encryption`
- **Purpose:** Validates qcow2 LUKS encryption header extension handling, and failure when crypto header extension is removed.
- **Important symbols/config:** create with `encrypt.format=luks`, secret `sec0`, manipulate header ext via `../qcow2.py`.
- **Dependencies/integration:** requires working LUKS; checks via `qemu-img info/check`.
- **Risks/study notes:** Good low-level metadata regression: detects “Missing CRYPTO header for crypt method 2”.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qcow2-encryption.out`
- **Purpose:** Golden transcript: encrypted image passes check; deleting crypto header triggers expected open/check failures.
- **Risk:** Error text matching may need updates if wording changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qcow2-internal-snapshots`
- **Purpose:** End-to-end internal snapshot behavior: save/load/delete, qemu-img snapshot apply, COW correctness, and incompatibility error cases.
- **Important symbols/config:** HMP `savevm/loadvm/delvm`, partial-cluster overwrite checks, unsupported option combos (`incoming`/`preconfig` with `loadvm`).
- **Dependencies/integration:** qcow2-specific; requires snapshot-capable image options.
- **Risks/study notes:** Broad functional coverage including negative paths; useful reference for snapshot constraints on inactive images.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qcow2-internal-snapshots.out`
- **Purpose:** Golden transcript confirms snapshot data rollback semantics and expected error messages for invalid operations.
- **Risk:** Timestamp/size fields filtered; logic remains but exact monitor text can drift.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/tests/qemu-img-bitmaps`
- **Purpose:** Comprehensive CLI bitmap lifecycle test for `qemu-img` (add/enable/disable/clear/remove/merge/convert/corruption handling).
- **Important symbols/config:** base/orig chain with bitmaps `b0..b4`, convert `--bitmaps` vs `--skip-broken-bitmaps`, NBD export with `-B` and map via `x-dirty-bitmap`.
- **Dependencies/integration:** `common.nbd`, qcow2-only bitmap support, corruption induced via `qemu-io abort`.
- **Risks/study notes:** Core interoperability test between qcow2 bitmaps, convert, and NBD metadata exposure; especially important for backup/incremental workflows.

