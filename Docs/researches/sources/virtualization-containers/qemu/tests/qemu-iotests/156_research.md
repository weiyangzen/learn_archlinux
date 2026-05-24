# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/156

Source group: `group-036878-d390d0d6479e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/153`
- **Purpose:** Exhaustive lock-behavior matrix for image access across `qemu`, `qemu-img`, and `qemu-io`, especially `read-only`, `force-share`, and `-U` interactions.
- **Important symbols/config:** `_check_ofd()` (requires OFD lock support), `_run_qemu_with_images()`, loops over `opts1/opts2`, utility command sweep with and without `-U`, dynamic `drive_add/drive_del`.
- **Dependencies:** `common.rc`, `common.filter`, `common.qemu`; `qemu`, `qemu-img`, `qemu-io`; QMP/HMP commands.
- **Integration role:** Regression guard for lock semantics, unlock-on-close behavior, backing-chain/share cases, symlink aliasing, and conflict detection for `-U` vs `force-share`.
- **Risks:** Very sensitive to platform/kernel lock semantics and CLI option support differences; broad matrix means failures can be noisy.
- **Study notes:** Key invariant is “shared read-only + `force-share=on` is allowed; write locks are exclusive”; verify lock release after `drive_del`.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/153.out`
- **Purpose:** Golden output proving expected lock acceptance/rejection paths.
- **Important observations:** Confirms rejection of `readonly=off,force-share=on`; shows lock error text for conflicting opens; validates some `-U` options unsupported on certain subcommands; demonstrates unlock after `drive_del`.
- **Integration role:** Oracle for lock error wording/behavior and command compatibility matrix.
- **Risks:** Output tied to exact diagnostics and option parsing behavior.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/154`
- **Purpose:** qcow2 `write_zeroes` correctness with backing files, especially partial/unaligned/multi-cluster cases and tail-cluster behavior.
- **Important symbols/config:** `CLUSTER_SIZE` variations, many geometric scenarios documented inline (`XX/00/--` diagrams), `qemu-img map --output=json` checks.
- **Dependencies:** `common.rc`, `common.filter`; Linux; qcow2 with compat != 0.10.
- **Integration role:** Validates COW/zero-cluster decisions and preservation of non-zero backing data under edge alignments.
- **Risks:** Geometry-heavy test can fail with subtle allocator/zero-optimization changes.
- **Study notes:** Treat comments as spec: whether zeroing should allocate `data`, `zero`, or preserve backing bytes.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/154.out`
- **Purpose:** Reference output for all geometry scenarios in 154.
- **Important observations:** JSON map segments prove when clusters are `present`, `zero`, or `data`; reads verify preserved/non-preserved regions exactly.
- **Integration role:** Confirms physical mapping decisions, not just logical read correctness.
- **Risks:** Strongly coupled to map granularity and qcow2 metadata behavior.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/155`
- **Purpose:** Ensures mirror/commit completion preserves correct backing BDS topology, especially in `existing` modes.
- **Important symbols/config:** `BaseClass`, `MirrorBaseClass`, matrix of subclasses (`drive-mirror`, `blockdev-mirror`, reopen/snapshot attachment, iothread variants), `assertIntactSourceBackingChain()`.
- **Dependencies:** Python `iotests`, QMP APIs (`blockdev-add`, `blockdev-mirror`, `blockdev-reopen`, `blockdev-snapshot`, `block-commit`).
- **Integration role:** Regression guard for node graph correctness after block jobs complete.
- **Risks:** Dependent on QMP schema/field stability (`query-block`, `query-named-block-nodes`).
- **Study notes:** Distinguishes “default inferred backing” vs explicitly supplied/opened backing chain at completion boundary.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/155.out`
- **Purpose:** Test runner summary for 155.
- **Important observations:** `Ran 31 tests`, `OK` indicates full matrix passes.
- **Integration role:** Confirms broad topology matrix is stable.
- **Risks:** No per-case detail; failures require rerun with verbose investigation.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/156`
- **Purpose:** Emulates oVirt-style storage migration with `drive-mirror mode=existing sync=top` while backing chain is copied externally.
- **Important symbols/config:** Snapshot creation (`blockdev-snapshot-sync`), mirror convergence wait (`BLOCK_JOB_READY`), external `cp` + `qemu-img rebase -u`, source deletion, online/offline data validation.
- **Dependencies:** `common.rc/filter/qemu`, QMP/HMP, shell `cp`.
- **Integration role:** Verifies runtime switchover to destination chain works even if source images disappear afterward.
- **Risks:** Timing-sensitive around job readiness/completion; assumes local filesystem copy semantics.
- **Study notes:** This is a workflow-level integration test, not just a single command behavior test.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/156.out`
- **Purpose:** Oracle for migration workflow from 156.
- **Important observations:** Shows full job lifecycle events (`created`→`running`→`ready`→`completed`→`null`), and correct pattern reads both online and offline.
- **Integration role:** Confirms data continuity through migration handoff.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/157`
- **Purpose:** Tests write-cache effective mode precedence between backend cache mode and qdev `write-cache`.
- **Important symbols/config:** `run_qemu()`, matrix over `cache={writeback,writethrough}` and `write-cache={auto,on,off}`.
- **Dependencies:** `common.rc/filter`; requires `virtio-blk`.
- **Integration role:** Guards CLI/qdev config resolution for cache policy.
- **Risks:** Sensitive to default argument syntax path (`IMGOPTSSYNTAX`) and secret handling branch.
- **Study notes:** Core rule validated: explicit qdev `write-cache` can override backend behavior.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/157.out`
- **Purpose:** Expected cache-mode results for the matrix.
- **Important observations:** Confirms override cases (`write-cache=off` forcing writethrough; `on` forcing writeback).
- **Integration role:** Human-readable evidence of precedence logic.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/158`
- **Purpose:** Encrypted qcow/qcow2 read/write behavior across backing chain.
- **Important symbols/config:** `SECRET`, `--object secret...`, image-opts strings with both top and backing `encrypt.key-secret`.
- **Dependencies:** `common.rc/filter`, `_require_secret`; formats `qcow`/`qcow2`.
- **Integration role:** Validates encryption key propagation through backing reads and partial overlay writes.
- **Risks:** Secret wiring and option-string correctness are brittle.
- **Study notes:** Demonstrates mixed access: base pattern remains visible where overlay only partially overwrites.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/158.out`
- **Purpose:** Golden output for encrypted chain behavior.
- **Important observations:** Full-image base write/read succeeds; overlay partial write/read verifies expected split patterns.
- **Integration role:** Confirms encryption + backing semantics jointly.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/159`
- **Purpose:** Validates `qemu-img dd` correctness for multiple `bs` values (including non-power-of-two).
- **Important symbols/config:** `TEST_SIZES="5 512 1024 1999 1K 64K 1M"`.
- **Dependencies:** `common.rc/filter/pattern`; generic formats except LUKS.
- **Integration role:** Regression test for `dd` chunking logic.
- **Risks:** Mostly coverage breadth, low complexity.
- **Study notes:** Uses `qemu-img compare` after each conversion as canonical equality check.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/159.out`
- **Purpose:** Oracle confirming each block size path produces identical image.
- **Important observations:** Every case ends with “Images are identical.”
- **Integration role:** Confirms no data corruption from block sizing.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/160`
- **Purpose:** Tests `qemu-img dd` `skip` option behavior.
- **Important symbols/config:** `TEST_SKIP_BLOCKS="1 2 30 30K"`; cross-check with host `dd` output.
- **Dependencies:** `common.rc/filter/pattern`; raw format; Linux.
- **Integration role:** Ensures skip-offset semantics align with standard `dd`.
- **Risks:** Relies on host `dd` semantics and suppressed stderr from qemu-img dd.
- **Study notes:** Good differential strategy: compare qemu-img result with native `dd`.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/160.out`
- **Purpose:** Golden output for skip option cases.
- **Important observations:** All skip values produce healthy images and identical compare results.
- **Integration role:** Confirms parity with expected skip behavior.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/161`
- **Purpose:** Verifies backing image can be reopened with new options after `block-stream`/`block-commit`.
- **Important symbols/config:** three phases; `qemu-io reopen -o backing.detect-zeroes=on`; job commands.
- **Dependencies:** `common.rc/filter/qemu`; formats supporting `bdrv_change_backing_file`.
- **Integration role:** Guards graph transition correctness after chain-modifying jobs.
- **Risks:** Uses fixed `sleep 0.5` instead of explicit event waits.
- **Study notes:** Focus is operational reopen viability, not data pattern validation.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/161.out`
- **Purpose:** Oracle for successful reopen after stream/commit.
- **Important observations:** Reopen returns empty success string; job lifecycle events present.
- **Integration role:** Confirms no reopen failure in post-job states.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/162`
- **Purpose:** Type-robustness tests for runtime options in `nbd`, `ssh`, `blkdebug`.
- **Important symbols/config:** JSON image specs with intentionally wrong types; checks `bdrv_refresh_filename()` safety.
- **Dependencies:** `common.rc/filter`; requires `ssh` driver; ephemeral `qemu-nbd` setup.
- **Integration role:** Prevents crashes/misparsing when QDict value types differ from expected strings/ints.
- **Risks:** Network/service/environment dependent (`qemu-nbd` port loop, local socket paths).
- **Study notes:** Distinguishes “must not crash” from “must reject with specific semantic error”.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/162.out`
- **Purpose:** Expected diagnostics for type-handling tests.
- **Important observations:** NBD accepts weird host type without crash; SSH rejects float `port`; blkdebug filename refresh includes numeric config.
- **Integration role:** Oracle for graceful failure and canonicalized filename behavior.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/163`
- **Purpose:** Shrink-image tests for raw/qcow2 with metadata integrity checks.
- **Important symbols/config:** `ShrinkBaseClass`; custom qcow2 structural checks (`l1`/refcount table inspection), tests for empty/sequential/random writes.
- **Dependencies:** Python `iotests`, `qcow2` parser module, `qemu-img`, `qemu-io`.
- **Integration role:** Validates resize-shrink correctness and qcow2 metadata sanity across cluster/refcount configurations.
- **Risks:** Internal-format checks can break with legitimate layout evolutions.
- **Study notes:** Strong test: compares data image against reference and also inspects metadata internals.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/163.out`
- **Purpose:** Runner summary for shrink suite.
- **Important observations:** 9 tests pass.
- **Integration role:** Signals all geometry/config variants in 163 are stable.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/165`
- **Purpose:** Persistent dirty bitmap persistence and reopen RW/RO transitions.
- **Important symbols/config:** `block-dirty-bitmap-add persistent=true`, SHA256 debug command, `blockdev-reopen` to switch RO→RW.
- **Dependencies:** Python `iotests`; qcow2; QMP debug bitmap API.
- **Integration role:** Ensures bitmaps survive shutdown/reopen and RO mode blocks bitmap mutation until reopened RW.
- **Risks:** Uses debug-only hash API (`x-debug-*`), which is less stable than public interfaces.
- **Study notes:** Hash comparison offers compact verification of bitmap content changes.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/165.out`
- **Purpose:** Summary for persistent bitmap tests.
- **Important observations:** 2 tests pass.
- **Integration role:** Indicates persistence and reopen mutability behavior validated.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/170`
- **Purpose:** Baseline `qemu-img dd` conversion sanity test.
- **Important symbols/config:** Single 1M image fill + dd convert + compare.
- **Dependencies:** `common.rc/filter/pattern`; generic formats except LUKS.
- **Integration role:** Smoke test for `dd` codepath.
- **Risks:** Minimal coverage by design.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/170.out`
- **Purpose:** Oracle for baseline dd flow.
- **Important observations:** Image checks clean; compare identical.
- **Integration role:** Fast regression indicator.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/171`
- **Purpose:** Tests raw driver `offset`/`size` bounds enforcement, including reopen with new bounds.
- **Important symbols/config:** `img_json()` builds raw+file JSON; `do_general_test()` exercises read/write/writev/discard/zeroes at/over boundaries.
- **Dependencies:** `common.rc/filter`; raw; Linux.
- **Integration role:** Guards virtual sub-range isolation of raw file and boundary I/O error semantics.
- **Risks:** Heavy reliance on exact `EIO` behavior at boundaries.
- **Study notes:** Reopen scenario confirms runtime remapping of accessible window.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/171.out`
- **Purpose:** Expected boundary behavior for 171.
- **Important observations:** In-range ops succeed; crossing/at-end ops fail; hex dumps prove offset translation and non-overwrite outside range.
- **Integration role:** Concrete oracle for fence enforcement and reopen effect.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/172`
- **Purpose:** Comprehensive floppy-device CLI configuration behavior on PC machine.
- **Important symbols/config:** `check_floppy_qtree()` parses `info qtree/info block`; scenarios cover `-fda/-fdb`, `-drive`, `-device`, `-global`, conflicts, unit limits, block-size/write-cache options.
- **Dependencies:** `common.rc/filter`; qcow2; Linux; machine must be `pc`.
- **Integration role:** Regression net for legacy floppy wiring and conflict resolution in CLI/device graph.
- **Risks:** Highly output-format sensitive; HMP/qtree text parsing fragile.
- **Study notes:** Encodes precedence/conflict rules for mixed legacy and modern configuration styles.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/172.out`
- **Purpose:** Large golden output for floppy topology and errors.
- **Important observations:** Confirms defaults, valid compositions, and explicit conflict errors (“unit in use”, “drive already in use”, global/device conflicts, max 2 units).
- **Integration role:** Canonical behavior contract for floppy device plumbing.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/173`
- **Purpose:** Tests QAPI lookup of protocol-based images when backing filename is relative.
- **Important symbols/config:** `blockdev-snapshot-sync`, `change-backing-file` to `image.base` (relative), then `block-stream` with absolute `base`.
- **Dependencies:** `common.rc/filter/qemu`; qcow2 over `nfs` protocol support.
- **Integration role:** Validates chain resolution in management APIs under relative backing strings.
- **Risks:** Protocol/backing resolution edge cases may vary by path context.
- **Study notes:** Minimal data movement; focuses on metadata/path resolution correctness.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/173.out`
- **Purpose:** Oracle for successful QMP command sequence.
- **Important observations:** All QMP calls return success; stream job completes with zero copied bytes (expected for this setup).
- **Integration role:** Confirms no lookup failure with relative backing name.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/174`
- **Purpose:** Ensures `qemu-io` returns non-zero exit code on failures.
- **Important symbols/config:** Wrong-format read and missing-file read; explicit shell exit checks (`$? -eq 1`).
- **Dependencies:** `common.rc/filter`; non-raw tested image creation via `IMGFMT=raw` scratch path.
- **Integration role:** CLI contract test for failure exit status.
- **Risks:** Assumes exact exit code `1` (not merely non-zero).
- **Study notes:** No output assertions; purely process-status validation.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/174.out`
- **Purpose:** Minimal output oracle for exit-code test.
- **Important observations:** No extra diagnostics required; reaching `*** done` implies both failure checks passed.
- **Integration role:** Confirms harness-level expectation.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/175`
- **Purpose:** Raw preallocation behavior (`off/full/falloc`) and `block_resize` allocation effects.
- **Important symbols/config:** `_filter_blocks()` normalizes FS-dependent block accounting; `_block_resize()` via QMP; cache mode forced.
- **Dependencies:** `common.rc/filter`; raw; Linux; disk usage/stat support.
- **Integration role:** Validates storage allocation semantics observable at filesystem block level.
- **Risks:** Filesystem variability mitigated but not fully eliminated.
- **Study notes:** Distinguishes logical size from allocated blocks; resize from zero should stay minimally allocated.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/175.out`
- **Purpose:** Expected allocation classes for preallocation and resize cases.
- **Important observations:** `off`/default => min allocation; `full`/`falloc` => max allocation; `block_resize` remains min allocation.
- **Integration role:** Confirms preallocation modes map to expected disk usage.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/176`
- **Purpose:** Commit behavior in backing chains with slow-path qcow2 features (internal snapshot or persistent bitmap), including implicit top-emptying semantics.
- **Important symbols/config:** `reason in {snapshot,bitmap}` × four commit passes; large >2G non-cluster-aligned image; map checks and feature-preservation checks.
- **Dependencies:** `common.rc/filter/pattern`; qcow2 compat 1.1+; QMP for bitmap operations.
- **Integration role:** Regression guard for commit target defaults/`-d` behavior and metadata-preserving slow path near historically problematic 2G boundary.
- **Risks:** Expensive and complex; map output expectations tightly coupled to allocator.
- **Study notes:** Key behavioral split: implicit commit target can empty top; explicit `-b`/`-d` preserves top allocations differently.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/176.out`
- **Purpose:** Golden output for all snapshot/bitmap commit passes.
- **Important observations:** Shows expected read patterns per pass, map layouts for base/intermediate/top, and persistence of triggering feature (`snap` list or bitmap hash).
- **Integration role:** Detailed oracle for commit semantics plus slow-path feature retention.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/177`
- **Purpose:** Corner-case geometry tests using blkdebug-imposed limits (alignment, max transfer, non-power-of-two zero/discard bounds).
- **Important symbols/config:** `options=driver=blkdebug,image.driver=qcow2`; varying `limits`; `verify_io()` adapts expectations for compat 0.10 vs newer.
- **Dependencies:** `common.rc/filter`; qcow2; file/fuse.
- **Integration role:** Validates request splitting and semantics under constrained block limits.
- **Risks:** Behavior conditioned on qcow2 compat mode and discard semantics.
- **Study notes:** Good example of runtime capability shaping via blkdebug to force rare code paths.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/177.out`
- **Purpose:** Oracle for geometry-constrained operations.
- **Important observations:** Operations succeed under constraints; final patterned reads and `qemu-img check` pass.
- **Integration role:** Confirms no data corruption under unusual transfer geometry.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/178`
- **Purpose:** Comprehensive `qemu-img measure` validation and estimation-vs-conversion checks.
- **Important symbols/config:** input validation matrix; `convert_and_show_size()` asserts converted size does not exceed measured requirements; tests human/json outputs, snapshots, backing, preallocation, LUKS.
- **Dependencies:** `common.rc/filter/pattern`; raw/qcow2; Linux; working LUKS.
- **Integration role:** Contract test for measure CLI semantics and space estimation correctness across scenarios.
- **Risks:** Sensitive to format implementation changes that alter metadata overhead.
- **Study notes:** “Proof in pudding” approach (actual convert size vs estimate) is the critical integration check.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/178.out.qcow2`
- **Purpose:** Expected output when target `IMGFMT=qcow2`.
- **Important observations:** Shows validation errors, large-size limits (including too-large failure), required vs fully-allocated sizes, optional `bitmaps` field, and converted file sizes.
- **Integration role:** Baseline for qcow2 overhead/accounting behavior.
- **Risks:** Numerical values can change if qcow2 metadata layout defaults change.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/178.out.raw`
- **Purpose:** Expected output when target `IMGFMT=raw`.
- **Important observations:** For raw, required and fully-allocated are equal; large sizes accepted up to huge extents; converted sizes match direct expectations.
- **Integration role:** Baseline for raw measure semantics and contrasts with qcow2 behavior.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/179`
- **Purpose:** Tests `write zeroes` with and without unmap (`-u`) in qcow2 with backing file, including optimization behavior.
- **Important symbols/config:** Multiple region patterns (aligned/unaligned/mapped/unmapped/backing overrides), `map` checks, final `blkdebug` config injecting `l2_update` errors to verify no unnecessary metadata updates.
- **Dependencies:** `common.rc/filter`; qcow2 compat != 0.10; Linux; temporary `blkdebug.conf`.
- **Integration role:** Verifies semantic difference between zeroing vs unmapping and cache/path optimizations that avoid metadata churn.
- **Risks:** Assumes cluster-size-related offsets remain suitable; optimization checks rely on error injection behavior.
- **Study notes:** Final blkdebug phase is key: writes to already-zero clusters should avoid L2 updates entirely.

