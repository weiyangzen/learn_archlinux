# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/055

Source group: `group-036873-020160565cce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/048.out`
- **Purpose:** Golden output for iotest 048, validating resize/content-compare behavior under multiple write patterns.
- **Important signals:** `Image resized.`, `Warning: Image size mismatch!`, `Strict mode: Image size mismatch!`, `Content mismatch at offset ...`, exit markers `0/1`.
- **Dependencies:** Produced by test harness (`qemu-img`, `qemu-io`, compare helpers), with speed/timing normalized (`X`, `XX:XX`).
- **Integration role:** Regression oracle for mismatch handling semantics (warning vs strict failure) and post-resize data verification.
- **Risks / study notes:** Output is highly message-string-sensitive; any diagnostic wording change will break expected output.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/049`
- **Purpose:** Exercises `qemu-img create` option parsing for sizes and qcow2 options.
- **Important symbols/config:** `test_qemu_img()`, `filter_test_dir()`, size matrices (valid/invalid), checks for `compat`, `preallocation`, `encryption`, `lazy_refcounts`, empty backing name.
- **Dependencies:** `common.rc`, `common.filter`, `_supported_fmt qcow2`, `_require_secret`, `$QEMU_IMG`.
- **Integration role:** CLI parser contract test for both positional size and `-o` key/value path.
- **Risks / study notes:** Broadly tied to exact error wording; parser UX changes require `.out` updates.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/049.out`
- **Purpose:** Expected transcript for 049 parser tests.
- **Important signals:** Accepted suffixes (`k/K/M/G/T`, decimals), duplicate size rejection, invalid size diagnostics, compat/preallocation/lazy-refcount validation.
- **Dependencies:** Normalized `TEST_DIR` filtering.
- **Integration role:** Confirms parity between positional and `-o size=` parsing.
- **Risks / study notes:** Includes multi-line help text for invalid `size`; brittle against minor phrasing changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/050`
- **Purpose:** Validates `qemu-img rebase` correctness when top image contains zero clusters.
- **Important symbols/config:** old/new backing images, `write -z` on overlay, `rebase -b ...`, post-rebase read pattern `0x00`.
- **Dependencies:** qcow2/qed formats, file/fuse protocols, `common.rc/filter`.
- **Integration role:** Ensures zero clusters remain semantically zero after backing switch.
- **Risks / study notes:** Assumes zero-write path and rebase semantics are stable across formats.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/050.out`
- **Purpose:** Golden output for 050.
- **Important signals:** successful format/write/rebase/read sequence and `*** done`.
- **Dependencies:** Placeholder throughput filtering.
- **Integration role:** Confirms no mismatch/error after rebase.
- **Risks / study notes:** Minimal assertions; relies on command success and absence of explicit errors.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/051`
- **Purpose:** Large matrix test for `-drive`/blockdev command-line parsing and policy enforcement.
- **Important symbols/config:** `run_qemu()`, `do_run_qemu()`, many sections: unknown options, node-name rules, backing override, lazy refcounts, media requirements, iothread attach, cache modes, alias conflicts, throttling bounds, snapshot mode.
- **Dependencies:** qcow2 + file, `nbd` driver required; PC-only branches (`lsi53c895a`, IDE/floppy behaviors).
- **Integration role:** High-coverage CLI compatibility gate for block layer option parsing.
- **Risks / study notes:** Very output-fragile; machine-dependent branches split baseline (`051.out` vs `051.pc.out`).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/051.out`
- **Purpose:** Non-PC (or reduced branch) expected output for 051.
- **Important signals:** canonical error strings for invalid options/aliases/limits, snapshot-on semantics, temp snapshot path failure case.
- **Dependencies:** QEMU monitor + HMP/qemu-io interactions.
- **Integration role:** Regression baseline for generic parsing behavior independent of PC-only devices.
- **Risks / study notes:** Partial coverage vs pc variant; keep both outputs synchronized with section gating logic.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/051.pc.out`
- **Purpose:** PC-machine-specific expected output for 051.
- **Important signals:** extra media/device/iothread/read-only checks for IDE/SCSI/floppy paths.
- **Dependencies:** `QEMU_DEFAULT_MACHINE=pc`, `lsi53c895a` availability.
- **Integration role:** Captures legacy machine-specific block-device attachment semantics.
- **Risks / study notes:** Most environment-sensitive baseline in this set.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/052`
- **Purpose:** Tests snapshot-open (`-s` / `BDRV_O_SNAPSHOT`) read/write behavior via `qemu-io`.
- **Important symbols/config:** `_supported_fmt generic`, restricted cache modes, full-image zero init/read, then snapshot write and verify original unchanged.
- **Dependencies:** `qemu-io` snapshot mode, file protocol.
- **Integration role:** Ensures snapshot writes are redirected and do not persist to backing image.
- **Risks / study notes:** Large full-image IO may be slow; correctness check is pattern-based.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/052.out`
- **Purpose:** Golden output for snapshot-write non-persistence test.
- **Important signals:** final read still pattern `0` after snapshot write pattern `0xa`.
- **Dependencies:** filtered timing placeholders.
- **Integration role:** Confirms semantic contract of `BDRV_O_SNAPSHOT`.
- **Risks / study notes:** No direct diff output; inferred from successful pattern read.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/053`
- **Purpose:** Validates `qemu-img convert -c` when image size (512 B) is smaller than cluster size.
- **Important symbols/config:** single-sector image creation, compressed conversion, `_check_test_img`, virtual size grep.
- **Dependencies:** qcow2/qcow formats, `qemu-img`, `qemu-io`.
- **Integration role:** Guards edge-case conversion correctness for tiny images.
- **Risks / study notes:** Depends on exact `virtual size:` output format.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/053.out`
- **Purpose:** Expected output for tiny-image compressed conversion.
- **Important signals:** “No errors were found”, virtual size remains `512 B`, read pattern matches.
- **Dependencies:** filtered throughput/timestamps.
- **Integration role:** Baseline for non-rounded virtual size preservation.
- **Risks / study notes:** Sensitive to wording from `qemu-img check/info`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/054`
- **Purpose:** Tests rejection of huge qcow2 sizes (~1 EB), including forged header path.
- **Important symbols/config:** direct oversized create, then `qcow2.py set-header size` followed by `_check_test_img`.
- **Dependencies:** qcow2 format only; `qcow2.py` helper.
- **Integration role:** Overflow/upper-bound safety coverage.
- **Risks / study notes:** Assumes specific size limits and associated error strings.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/054.out`
- **Purpose:** Golden output for oversize image handling.
- **Important signals:** explicit failures: “image size is too large” and “Image is too big”.
- **Dependencies:** filtered paths.
- **Integration role:** Confirms both create-time and open-time oversized protections.
- **Risks / study notes:** Dual failure modes are intentional; both should remain tested.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/055`
- **Purpose:** Python `unittest` suite for `drive-backup` and `blockdev-backup` jobs (cancel/pause/speed/errors/transactions/compression).
- **Important symbols/config:** classes `TestSingleDrive`, `TestSetSpeed`, `TestSingleTransaction`, `TestCompressedToQcow2`, `TestCompressedToVmdk`; helpers `do_test_*`; QMP commands (`blockdev-backup`, `block-job-*`, `transaction`).
- **Dependencies:** `iotests` framework, QMP event checks, `blkdebug`, optional vmdk support.
- **Integration role:** Core regression coverage for backup job lifecycle and API behavior.
- **Risks / study notes:** comment says `# MB` while value is bytes expression; failure-path robustness depends on event timing.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/055.out`
- **Purpose:** Test-run summary baseline for 055.
- **Important signals:** `Ran 40 tests`, `OK`.
- **Dependencies:** Python unittest runner.
- **Integration role:** Quick pass/fail sentinel for broad backup coverage.
- **Risks / study notes:** No per-test transcript; failures require rerun with verbose context.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/056`
- **Purpose:** Additional backup tests focused on `sync=none/top`, notifier behavior, overlap writes, and `auto_dismiss` semantics.
- **Important symbols/config:** classes `TestSyncModesNoneAndTop`, `TestBeforeWriteNotifier`, `BackupTest`; helper `qmp_backup_wait`.
- **Dependencies:** `iotests`, `blkdebug`, QMP/HMP qemu-io interactions.
- **Integration role:** Verifies nuanced backup correctness under concurrent writes and error/dismissal states.
- **Risks / study notes:** `qmp_backup_wait()` references `qerror` (undefined) on failure path; latent bug if error branch is hit.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/056.out`
- **Purpose:** Summary baseline for 056.
- **Important signals:** `Ran 10 tests`, `OK`.
- **Dependencies:** unittest.
- **Integration role:** Confirms advanced backup behavior remains stable.
- **Risks / study notes:** As with 055.out, lacks detail for pinpointing regressions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/057`
- **Purpose:** Tests internal snapshot create/delete via QMP and transactions.
- **Important symbols/config:** base class `ImageSnapshotTestCase`, methods `createSnapshotInTransaction`, `verifySnapshotInfo`, `deleteSnapshot`; test classes for single/multi transaction and delete variants.
- **Dependencies:** qcow2 only, `query-block`, `blockdev-snapshot-*-internal-sync`.
- **Integration role:** API-level contract for internal snapshot metadata operations.
- **Risks / study notes:** `test_error_exist` appears to pass a snapshot dict instead of name string (`name: self.expect[0]['snapshots'][0]`), so error cause may differ from intent.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/057.out`
- **Purpose:** Summary baseline for snapshot tests.
- **Important signals:** `Ran 12 tests`, `OK`.
- **Dependencies:** unittest.
- **Integration role:** Sanity gate for snapshot command semantics.
- **Risks / study notes:** No detailed output; intent-vs-error-source mismatches can hide.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/058`
- **Purpose:** Validates exporting internal snapshots through `qemu-nbd` and converting snapshots with `qemu-img`.
- **Important symbols/config:** `_export_nbd_snapshot` / `_export_nbd_snapshot1` (`-l sn1` vs `-l snapshot.name=sn1`), converted image checks.
- **Dependencies:** `common.nbd`, Linux-only, `QEMU_NBD` required, qcow2 internal snapshots.
- **Integration role:** Ensures snapshot selectors work consistently across NBD export and convert paths.
- **Risks / study notes:** Requires functioning unix-socket NBD setup; platform constrained.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/058.out`
- **Purpose:** Expected output for snapshot export/convert verification.
- **Important signals:** live image shows newer patterns (`0xc/0xd`), exported/converted snapshot shows older (`0xa/0xb`) across both selector syntaxes.
- **Dependencies:** filtered IO stats.
- **Integration role:** Confirms snapshot point-in-time fidelity.
- **Risks / study notes:** Subtle but strong semantic test for snapshot name parsing aliases.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/059`
- **Purpose:** Broad VMDK low-level robustness/feature test (corruption checks, subformats, huge extents, mapping, sample images).
- **Important symbols/config:** header offset pokes (`capacity_offset`, `granularity_offset`, `grain_table_size_offset`), subformats (`monolithicFlat`, `twoGbMaxExtentFlat`, `streamOptimized`), JSON filename tests (`blkdebug` vs `quorum`), sample images.
- **Dependencies:** VMDK format only, Linux, helper funcs (`poke_file`, `_use_sample_img`).
- **Integration role:** Main guardrail for VMDK parser correctness and large-image behavior.
- **Risks / study notes:** Very broad and brittle; huge output and many exact diagnostics.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/059.out`
- **Purpose:** Golden output for VMDK robustness matrix.
- **Important signals:** expected corruption errors (granularity/L1/L2), subformat behaviors, extent listings, map output across extents, large-capacity sample rejection.
- **Dependencies:** extensive filtered path/CID placeholders.
- **Integration role:** Canonical expected behavior for VMDK edge cases and safety checks.
- **Risks / study notes:** Massive descriptor listing increases maintenance overhead for minor format-output changes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/060`
- **Purpose:** QCOW2 corruption/overlap stress test with repair flows and QMP corruption event checks.
- **Important symbols/config:** many crafted corruptions via `poke_file`; `OPEN_RW` with `overlap-check=all`; repeated `_check_test_img -r all`; QMP `BLOCK_IMAGE_CORRUPTED` tests.
- **Dependencies:** qcow2 compat 1.1, no external data file, refcount_bits=16; Linux; requires large file capacity (`_require_large_file 64G`); uses `qcow2.py`.
- **Integration role:** Critical safety net for metadata-overlap detection, fatal/non-fatal corruption behavior, and repairability.
- **Risks / study notes:** Heavy, environment-dependent, and intentionally probes unstable/error-prone states; output order can be slightly nondeterministic (noted by `_filter_io_error` comment).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/060.out`
- **Purpose:** Expected output transcript for QCOW2 corruption scenarios.
- **Important signals:** `Marking image as corrupt` messages, `incompatible_features [1]` toggling, repair summaries, resize retry behavior, QMP `BLOCK_IMAGE_CORRUPTED` events with `fatal` true/false.
- **Dependencies:** filtered timestamps/path/imgfmt placeholders.
- **Integration role:** Regression oracle for corruption detection severity and repair workflow outcomes.
- **Risks / study notes:** Most diagnostically rich baseline here; fragile to message wording and internal check ordering.

