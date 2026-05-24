# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/123

Source group: `group-036875-2923c0b2d82f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/089.out`
- **Purpose:** Golden output for test 089, validating nested image/backing behavior, `backing:null`, blkdebug error injection, `qemu-img info`, and option-merging.
- **Important checks shown:** Pattern mismatch detection at offset 0 in nested case; expected I/O error under blkdebug; stable parsed metadata (`cluster_size`, vmstate offset).
- **Dependencies/role:** Reference output consumed by iotests harness diffing.
- **Risks/study notes:** Placeholder timings are filtered (`X ops` etc.); semantic regressions are in event/order and error text.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/090`
- **Purpose:** Ensure `discard` on compressed qcow2 clusters behaves correctly.
- **Important symbols/config:** `_supported_fmt qcow2`; `_unsupported_imgopts data_file`; `IMG_SIZE=128K`; `qemu-io write -c`, `discard`, then `read -P 0`.
- **Dependencies:** `common.rc`, `common.filter`, `QEMU_IO`, `_check_test_img`.
- **Integration role:** Coverage for compressed-cluster discard correctness in qcow2 block layer.
- **Risks/study notes:** Restricted to file/nfs/fuse protocols and no external data file mode.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/090.out`
- **Purpose:** Expected transcript for test 090.
- **Key assertions:** Discard succeeds on second 64K region; zero-pattern readback passes; image check reports no errors.
- **Integration role:** Regression oracle for discard-on-compressed behavior.
- **Risk note:** Output depends on filtered perf text only, not throughput values.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/091`
- **Purpose:** Live migration test via monitor commands with shared disk.
- **Important symbols/config:** `MIG_FIFO`; `_launch_qemu` twice with `-incoming`; `migrate "exec: cat > FIFO"`; `info migrate` completion polling; post-migration write/flush.
- **Dependencies:** `common.qemu`, monitor command helpers, Linux, qcow2, cache mode support.
- **Integration role:** Validates migration state transitions and continued block I/O integrity.
- **Risks/study notes:** FIFO and monitor prompt timing can be flaky; verifies only specific write pattern region.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/091.out`
- **Purpose:** Golden output for migration flow.
- **Key assertions:** VM1 migration reaches completed; VM2 remains running and writable; final image pattern and `qemu-img check -r all` succeed.
- **Integration role:** Confirms migration + block consistency scenario.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/092`
- **Purpose:** qcow1 header/input validation negative tests.
- **Important symbols/config:** Hard-coded header offsets (`offset_cluster_bits`, `offset_l2_bits`, etc.); `poke_file` mutations; open/read attempts via `qemu-io`.
- **Dependencies:** `common.rc/filter`, Linux, qcow (qcow1) format support.
- **Integration role:** Ensures robust rejection of malformed qcow1 metadata.
- **Risks/study notes:** Offset assumptions are format-structure specific; brittle if qcow1 parser messages change.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/092.out`
- **Purpose:** Expected failure messages for malformed qcow1 fields.
- **Key assertions:** Explicit rejection of invalid cluster size/L2 size/image size/backing-file length.
- **Integration role:** Error-path regression oracle.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/093`
- **Purpose:** Python QMP/qtest suite for I/O throttling semantics.
- **Important symbols/config:** `ThrottleTestCase` with `configure_throttle`, `do_test_throttle`; limits (`bps`, `iops`, rd/wr variants), burst params (`*_max`, `*_max_length`), group behavior, removable media behavior.
- **Dependencies:** `iotests` Python framework, `null-aio`/`null-co`, QMP commands (`block_set_io_throttle`, `query-blockstats`, `query-block`), qtest clock stepping.
- **Integration role:** Broad coverage of throttle accounting, fairness across drives, group naming, member removal edge case, media swap persistence.
- **Risks/study notes:** Uses ±10% tolerance due to discrete scheduler; timing virtualized via qtest to reduce flakiness.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/093.out`
- **Purpose:** Unit-test pass summary.
- **Key assertions:** 10 tests ran, all OK.
- **Integration role:** Baseline pass signal for throttle suite.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/094`
- **Purpose:** Regression test for `drive-mirror` to NBD target with unusual format declaration path.
- **Important symbols/config:** Source raw drive in QEMU; QMP `drive-mirror` with target NBD and `'format': 'nbd'`; wait for `BLOCK_JOB_READY`, then `block-job-complete`.
- **Dependencies:** `common.qemu`, NBD protocol support.
- **Integration role:** Guards against historical swap/mirror bug path (notably around `bdrv_swap` lineage).
- **Risks/study notes:** Intentionally “not correct” format usage to preserve regression coverage.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/094.out`
- **Purpose:** Expected QMP job-event sequence for mirror-to-NBD.
- **Key assertions:** Job status transitions created→running→ready→waiting/pending→completed; clean shutdown.
- **Integration role:** Event-order contract for this mirror workflow.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/095`
- **Purpose:** Test block-commit where active/top layer virtual size exceeds base.
- **Important symbols/config:** Build chain: 5M base, 100M mid/top; run QMP `block-commit` with `top` set to middle; compare base `qemu-img info` pre/post.
- **Dependencies:** qcow2 + file/fuse, `common.qemu`.
- **Integration role:** Ensures commit can resize/propagate larger active layer into smaller base chain.
- **Risks/study notes:** Validates size transition, not deep data-content matrix.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/095.out`
- **Purpose:** Golden output for live commit+resize scenario.
- **Key assertions:** Commit job completes; base virtual size changes 5 MiB → 100 MiB.
- **Integration role:** Protects behavior of size propagation during commit.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/096`
- **Purpose:** Verify snapshot operation moves throttling config to new active layer.
- **Important symbols/config:** Node `base` with `throttling.group`, `throttling.iops-total`, `throttling.iops-size`; `blockdev-snapshot-sync` to `target`; `checkConfig()`.
- **Dependencies:** Python `iotests`, qcow2/file support.
- **Integration role:** Confirms throttle settings follow active node after live snapshot.
- **Risks/study notes:** `tearDown` assumes target file exists; test is narrow but important for policy continuity.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/096.out`
- **Purpose:** Pass summary for single snapshot-throttle test.
- **Key assertions:** 1 test, OK.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/097`
- **Purpose:** Validate `qemu-img commit` default/explicit target semantics and whether top is emptied.
- **Important symbols/config:** Four passes (`i=0..3`) with different commit flags (`default`, `-b`, `-d`, lower-base target); writes near >2G boundary (`len=2100MiB+512`).
- **Dependencies:** Backing-capable formats qcow/qcow2, `qemu-img map`, `qemu-io`.
- **Integration role:** Covers chain update rules and historical boundary issues near 2G.
- **Risks/study notes:** Heavily relies on map output interpretation; large offsets test critical for 32-bit boundary regressions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/097.out`
- **Purpose:** Expected per-pass map and read validation output.
- **Key assertions:** Pass 0 empties top; passes 1/2 keep top; pass 3 commits into base; map layout reflects ownership shifts.
- **Integration role:** Strong regression oracle for commit semantics across chain layers.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/098`
- **Purpose:** Test qcow2 `bdrv_make_empty` robustness under injected failures (no internal snapshots).
- **Important symbols/config:** Loop over blkdebug events (`l1_update`, `empty_image_prepare`, `reftable_update`, `refblock_alloc`); commit via `blkdebug:` URI; reopen/check repair.
- **Dependencies:** qcow2 compat=1.1 path, `common.pattern`, blkdebug support.
- **Integration role:** Ensures failed emptying can be recovered by subsequent open/check repair logic.
- **Risks/study notes:** Excludes external data files due injection limitations.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/098.out`
- **Purpose:** Expected recovery output under each injected failure event.
- **Key assertions:** Commit reports I/O error; subsequent checks repair leaks/refcount errors; final “No errors” each case.
- **Integration role:** Regression anchor for repairability of partial-empty failures.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/099`
- **Purpose:** Validate filename reporting/reconstruction for blkdebug/blkverify and JSON fallback.
- **Important symbols/config:** `run_qemu()` parses `query-block` `"file"` field; test matrix across plain syntax and `file.driver=*` composition.
- **Dependencies:** drivers `blkdebug`, `blkverify`; `common.filter`.
- **Integration role:** Ensures stable, correct file-name representation across protocol stacks and nested drivers.
- **Risks/study notes:** String-parsing via `grep/sed` is fragile to QMP shape changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/099.out`
- **Purpose:** Golden filenames for each construction path.
- **Key assertions:** blkverify reconstructs compact form; blkdebug without config emits JSON or `blkdebug::`; nested blkverify+blkdebug forces JSON.
- **Integration role:** Prevents regressions in introspection/filename canonicalization.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/101`
- **Purpose:** Raw short-file EOF behavior test.
- **Important symbols/config:** create 320-byte file via `dd`; `qemu-io read -P 0 0 512`.
- **Dependencies:** raw/file/Linux.
- **Integration role:** Confirms reads beyond physical EOF return zeroes for raw backend semantics.
- **Risks/study notes:** Minimal but important host-file edge case.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/101.out`
- **Purpose:** Expected EOF-zero read behavior output.
- **Key assertions:** 512-byte read succeeds with zero pattern.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/102`
- **Purpose:** Test `map` behavior on qcow2 images truncated to remove data cluster.
- **Important symbols/config:** create/write cluster, shrink with raw resize; `qemu-io map` and `qemu-img map`; second scenario truncates while QEMU holds file open.
- **Dependencies:** `common.qemu`, qcow2, file/fuse.
- **Integration role:** Ensures mapping tools handle truncation cleanly (internal and external truncation paths).
- **Risks/study notes:** Concurrent truncate path can be race-prone without prompt synchronization.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/102.out`
- **Purpose:** Expected mapping output for both truncation scenarios.
- **Key assertions:** Both commands still report 64KiB allocated region without crash.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/103`
- **Purpose:** Validate qcow2 metadata cache option validation and runtime viability.
- **Important symbols/config:** cache knobs (`cache-size`, `l2-cache-size`, `refcount-cache-size`, `l2-cache-entry-size`); invalid/valid matrix; COW with minimal cache.
- **Dependencies:** qcow2, qemu-io, snapshot command.
- **Integration role:** Protects option parser constraints and minimal-cache correctness.
- **Risks/study notes:** Comments note “0 is valid” edge semantics; error text is part of oracle.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/103.out`
- **Purpose:** Golden errors/successes for cache option combinations.
- **Key assertions:** Invalid combinations rejected; valid reads pass; minimal cache COW write succeeds.
- **Integration role:** Regression for config-validation logic.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/104`
- **Purpose:** Verify image creation/reporting for aligned and unaligned sizes.
- **Important symbols/config:** image sizes `1024` and `1234`; `_img_info`.
- **Dependencies:** multiple formats/protocol `generic`.
- **Integration role:** Checks virtual size rounding/reporting semantics.
- **Risks/study notes:** Unaligned 1234 shown as 1536 virtual for formats with granular allocation.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/104.out`
- **Purpose:** Expected info output for size reporting.
- **Key assertions:** 1KiB exact; 1234-byte request reported as 1.5KiB (1536 bytes).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/105`
- **Purpose:** Exercise huge virtual image (16T) with small reads/writes at low and high offsets.
- **Important symbols/config:** formats qcow2/vmdk/vhdx/qed; ops at `14T`.
- **Dependencies:** generic protocols; excludes certain VMDK subformats.
- **Integration role:** Large-address-space smoke test for block offsets and sparse handling.
- **Risks/study notes:** Functional only; does not measure allocation efficiency.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/105.out`
- **Purpose:** Golden output for large-image I/O.
- **Key assertions:** All 4K reads/writes succeed, including high offset.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/106`
- **Purpose:** Test raw preallocated resize growth/shrink rules and 2G boundary.
- **Important symbols/config:** `preallocation` modes `off/falloc/full`; expected disk-size floor checks; shrink disallow for preallocation modes; 2G overflow guard case.
- **Dependencies:** raw file/fuse Linux; `_require_disk_usage`.
- **Integration role:** Validates resize policy and allocation-size accounting.
- **Risks/study notes:** Uses filesystem-dependent “at least expected size” to avoid false failures.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/106.out`
- **Purpose:** Expected outputs across mode matrix.
- **Key assertions:** Growth resizes succeed; shrink with preallocation mode errors except `off`; 2G growth succeeds in `falloc/full`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/107`
- **Purpose:** Regression test that qcow2 L1 updates do not write garbage beyond metadata.
- **Important symbols/config:** Write 64k, then raw-read specific tail region (`offset 196616 len 65528`) expecting zeros.
- **Dependencies:** qcow2 + file/nfs/fuse.
- **Integration role:** Guards against uninitialized-data writes during metadata updates.
- **Risks/study notes:** Offset constants implicitly tied to layout for this image size.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/107.out`
- **Purpose:** Golden output for zero-read verification region.
- **Key assertions:** Tail raw read succeeds with pattern zero.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/108`
- **Purpose:** Extensive qcow2 refcount rebuild/repair scenarios including non-growable exports.
- **Important symbols/config:** Direct `poke_file` corruption; small `cluster_size=512` crafted layouts; reftable placement checks; loopdev vs QSD FUSE fallback; blockdev-create path.
- **Dependencies:** `common.qemu`, `qcow2.py`, losetup or FUSE support, Linux.
- **Integration role:** Deep regression coverage for `qemu-img check -r all` rebuild correctness and placement strategy.
- **Risks/study notes:** Highly layout-sensitive “XXX should be entry …” offsets; environment-dependent path (sudo/FUSE) is fragile.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/108.out`
- **Purpose:** Expected repair diagnostics across many corruption classes.
- **Key assertions:** Corruptions detected/repaired, reftable placement checks pass (`OK:` lines), block-device repair succeeds without growth requirement.
- **Integration role:** Canonical behavior for refcount rebuild edge cases.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/109`
- **Purpose:** Ensure raw write-protection against writing foreign image headers when format is probed.
- **Important symbols/config:** `drive-mirror` into raw target with/without explicit `'format':'raw'`; loops over format samples and sample images; checks `BLOCK_JOB_ERROR` vs `BLOCK_JOB_READY`.
- **Dependencies:** many format drivers + sample images; QMP block jobs.
- **Integration role:** Security/safety guard around raw probing restrictions on block 0 writes.
- **Risks/study notes:** Event timing and exact offsets vary by source format header size.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/109.out`
- **Purpose:** Large expected event transcript for header-protection matrix.
- **Key assertions:** Probed raw rejects dangerous writes (`Operation not permitted`/`BLOCK_JOB_ERROR`); explicit raw format allows mirroring; legit MBR allowed even when probed.
- **Integration role:** Regression oracle for raw-probing safety policy.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/110`
- **Purpose:** Test relative backing file resolution in complex BDS trees.
- **Important symbols/config:** reconstructable JSON file node, non-reconstructable blkdebug wrapping, quorum children without common directory.
- **Dependencies:** backing-capable formats (qed/qcow/qcow2/vmdk), file protocol.
- **Integration role:** Validates `actual path` resolution logic and fallback diagnostics.
- **Risks/study notes:** Filtering removes backing format variability (notably vmdk behavior).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/110.out`
- **Purpose:** Expected `qemu-img info` path-resolution outputs.
- **Key assertions:** Relative backing resolved when possible; still resolved through blkdebug via dirname path; quorum case reports cannot determine actual path.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/111`
- **Purpose:** Negative test for creating overlay with nonexistent backing and unspecified size.
- **Important symbols/config:** `_make_test_img -b "$TEST_IMG.inexistent"` only.
- **Dependencies:** formats with backing support; file/fuse.
- **Integration role:** Ensures create fails fast on missing backing image.
- **Risks/study notes:** Simple test, message-text-sensitive.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/111.out`
- **Purpose:** Expected failure output.
- **Key assertions:** “Could not open backing image” with ENOENT path.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/112`
- **Purpose:** Comprehensive qcow2 `refcount_bits` limits, snapshots, overflow, amend, and repair tests.
- **Important symbols/config:** helper `print_refcount_bits`; create/amend matrices across `refcount_bits` and `compat`; crafted on-disk pokes; overflow case with `-r all`; progress-walk regression check.
- **Dependencies:** qcow2 internals, `qemu-img`, `qemu-io`, direct file poking.
- **Integration role:** Core safety/compatibility coverage for refcount width feature.
- **Risks/study notes:** Highly coupled to on-disk offsets and current overflow handling; some failure modes intentionally leak clusters.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/112.out`
- **Purpose:** Golden output for all refcount width scenarios.
- **Key assertions:** Validity bounds enforced; compat=0.10 constraint to 16 bits; snapshot limits at low widths; amend transitions work/fail as designed; overflow guidance to use amend.
- **Integration role:** Reference for many qcow2 refcount behavior contracts.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/113`
- **Purpose:** Validate behavior when asking unsupported drivers/protocols for creation/amend options.
- **Important symbols/config:** bochs driver against `nbd://example.com`; convert to unsupported target; amend on non-amendable format.
- **Dependencies:** bochs driver available; raw/file/Linux base.
- **Integration role:** Clear UX/error-path coverage for unsupported operations.
- **Risks/study notes:** One command (`create`) includes odd stderr redirection syntax; still intent is explicit.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/113.out`
- **Purpose:** Expected unsupported-operation errors.
- **Key assertions:** bochs lacks image creation; selected format lacks amend support.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/114`
- **Purpose:** Test invalid qcow2 backing format metadata handling and override/rebase behavior.
- **Important symbols/config:** remove/add qcow2 backing-format header extension via `qcow2.py`; set invalid `"foo"`; open with/without `backing.driver` override; `rebase -u` requires `-F`.
- **Dependencies:** qcow2, Python helper script, Linux truncate.
- **Integration role:** Prevents unsafe probing when stored backing format is invalid; enforces explicit format requirements.
- **Risks/study notes:** Relies on header extension ID and tool behavior.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/114.out`
- **Purpose:** Golden output for invalid-backing-format path.
- **Key assertions:** Open fails with unknown driver `foo`; explicit override succeeds; rebase without `-F` rejected, with `-F` recovers usability.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/115`
- **Purpose:** Verify qcow2 correctness when refcount blocks are non-self-referential due to huge L1/refcount tables.
- **Important symbols/config:** `refcount_bits=64, cluster_size=512, preallocation=metadata, size=256M`; post-check allocation summary extraction.
- **Dependencies:** qcow2 internals + `qemu-img check`.
- **Integration role:** Ensures metadata overlap/refcount accounting remains valid at extreme table sizing.
- **Risks/study notes:** Designed around exact sizing math; fragile if defaults/layout logic changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/115.out`
- **Purpose:** Expected successful check summary.
- **Key assertions:** No errors and `100.00% allocated clusters`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/116`
- **Purpose:** Exercise QED open-path error handling for malformed images.
- **Important symbols/config:** Corrupt magic/cluster size/table size/header size/L1 offset/image size; truncation case.
- **Dependencies:** QED format support, Linux.
- **Integration role:** Crash-resistance and clean diagnostics for invalid QED input.
- **Risks/study notes:** QED is legacy/deprecated in many contexts; still useful for parser hardening.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/116.out`
- **Purpose:** Expected diagnostic messages for each corrupted QED scenario.
- **Key assertions:** Specific “invalid”/“not in QED format” errors per corruption type.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/117`
- **Purpose:** Test shared BDS nodes between backend trees via `blockdev-add`.
- **Important symbols/config:** create protocol node (`file`) and format node (`qcow2`) separately; HMP `qemu-io` write through format node.
- **Dependencies:** QMP + HMP bridge (`human-monitor-command`), `common.qemu`.
- **Integration role:** Basic graph-construction and data-path sanity for explicit node layering.
- **Risks/study notes:** Minimal scenario, but validates a foundational block graph pattern.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/117.out`
- **Purpose:** Golden QMP transcript for shared-node write.
- **Key assertions:** blockdev-add calls succeed; data write persists; image check clean.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/118`
- **Purpose:** Large Python suite for media change semantics (tray open/close, eject/insert/change), RO modes, and post-cycle block-job viability.
- **Important symbols/config:** Base classes (`ChangeBaseClass`, `GeneralChangeTestsBaseClass`), dynamic class generation for media/interface permutations, `blockdev-*` command matrix, `read_only_mode` tests, event handling for `DEVICE_TRAY_MOVED`.
- **Dependencies:** `iotests` QMP framework, machine type `pc`, image-format creation support across many drivers.
- **Integration role:** Broad contract suite for removable media state machine and user-visible semantics.
- **Risks/study notes:** Event timing and host permission behavior (root vs non-root) are significant variability points.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/118.out`
- **Purpose:** Pass summary of extensive media-change suite.
- **Key assertions:** 155 tests ran, all OK.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/119`
- **Purpose:** NBD-specific check that explicit driver can override protocol-open flags safely.
- **Important symbols/config:** QMP stdin script; `-drive ...,driver=nbd,file="$TEST_IMG"` then HMP `qemu-io read`.
- **Dependencies:** NBD protocol support, raw image baseline.
- **Integration role:** Regression for past crash path around protocol flag handling.
- **Risks/study notes:** “Should not crash” smoke test; minimal semantic assertions beyond successful read.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/119.out`
- **Purpose:** Expected no-crash output for test 119.
- **Key assertions:** QMP startup/read/shutdown succeed.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/120`
- **Purpose:** Non-NBD analog of explicit-driver override behavior.
- **Important symbols/config:** `-drive ... driver=raw,file.driver=$IMGFMT`; writes via monitor `qemu-io`; verify via plain and JSON `qemu-io`.
- **Dependencies:** generic format support excluding luks; raw driver required.
- **Integration role:** Confirms composed explicit driver stacks function and data path is correct.
- **Risks/study notes:** Depends on image format being embeddable as `file.driver`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/120.out`
- **Purpose:** Expected successful override/write/read transcript.
- **Key assertions:** 64KiB write then two successful read validations.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/121`
- **Purpose:** Test qcow2 refcount table growth corner cases and file-hole avoidance.
- **Important symbols/config:** Two crafted preallocation/resize scenarios around refcount growth conflicts; small cluster-size case verifies size increments with new refblock allocation.
- **Dependencies:** qcow2/file/fuse/Linux.
- **Integration role:** Guards against leaked/conflicting new refcount structures during growth.
- **Risks/study notes:** Tight dependence on cluster math and allocator behavior.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/121.out`
- **Purpose:** Golden output for refcount growth tests.
- **Key assertions:** Both conflict scenarios pass `No errors`; expected file sizes (`131072` then `132096`) confirm no holes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/122`
- **Purpose:** Broad `qemu-img convert` behavior suite (backing-aware conversion, zero handling, concatenation, compression, `-S`, `-n` semantics).
- **Important symbols/config:** Multiple scenario blocks; uses `-B`, `-c`, `-S`, `-n`, compat 1.1/0.10, multi-source concatenation, sparse threshold tests.
- **Dependencies:** qcow2/file/Linux; `qemu-img map/compare`, `qemu-io`.
- **Integration role:** Major regression matrix for convert logic and allocation/zero semantics.
- **Risks/study notes:** Very output-sensitive; many interactions between target compat level, zero clusters, and backing behavior.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/122.out`
- **Purpose:** Extensive golden output for convert scenario matrix.
- **Key assertions:** Correct map layouts and pattern reads across scenarios; expected rejection of invalid combinations (e.g., `-B` with concatenation, `-n` with `-o`).
- **Integration role:** High-value oracle for convert regressions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/123`
- **Purpose:** Validate `qemu-img convert` to NBD target (`-n`) works with raw source/target.
- **Important symbols/config:** creates local source image, writes pattern, converts to `$TEST_IMG` (NBD-backed in harness), verifies readback.
- **Dependencies:** NBD protocol support, raw format.
- **Integration role:** Basic convert-to-NBD functional coverage.
- **Risks/study notes:** Minimal case; no partial/sparse edge checks.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/123.out`
- **Purpose:** Expected output for convert-to-NBD test.
- **Key assertions:** Source write and destination read of full 1MiB pattern succeed.

