# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/013

Source group: `group-036870-95bae117a952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/001`
- **Purpose:** Baseline synchronous whole-image I/O sanity test (`read`, `write -P`, `read -P`) over a 128M image.
- **Important symbols/config:** `_supported_fmt generic`, `_supported_proto generic`, `size=128M`, `$QEMU_IO`, `_filter_qemu_io`, trap-based `_cleanup_test_img`.
- **Dependencies:** `common.rc` (env/helpers like `_make_test_img`, `$TEST_IMG`), `common.filter` (stable output filtering).
- **Integration role:** Foundational smoke test for block layer `bdrv_pread/bdrv_pwrite` behavior across formats/protocols.
- **Risks/study notes:** Very broad and shallow; catches gross regressions but not alignment, snapshot, or backing-chain edge cases.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/001.out`
- **Purpose:** Golden expected output for test `001`.
- **Important symbols/config:** Normalized throughput/timing placeholders (`X`, `XX:XX:XX.X`) show filter-driven nondeterminism removal.
- **Dependencies:** Output stability depends on `_filter_qemu_io` behavior and formatter line from image creation.
- **Integration role:** Pass/fail oracle in iotests diff workflow.
- **Risks/study notes:** If filter format changes, many `.out` files churn without functional regressions.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/002`
- **Purpose:** Test positional (`-p`) I/O and unaligned partial writes/reads with pattern verification.
- **Important symbols/config:** `_unsupported_imgopts "subformat=streamOptimized"`, targeted unaligned writes at offsets `66`, `512`, `800`, `66000`, `256k`.
- **Dependencies:** `common.rc`, `common.filter`, `qemu-io` `-pP` pattern mode.
- **Integration role:** Validates byte-accurate overwrite semantics and preservation of surrounding data.
- **Risks/study notes:** Stronger than `001` for overlap/unaligned boundaries; still no explicit crash/reopen durability check.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/002.out`
- **Purpose:** Expected transcript for unaligned positional I/O test.
- **Important symbols/config:** Explicit byte counts/offsets verify exact region coverage before/after writes.
- **Dependencies:** Relies on deterministic ordering of issued commands.
- **Integration role:** Ensures no accidental read-modify-write corruption around unaligned ranges.
- **Risks/study notes:** Performance placeholders hide timing regressions by design; correctness only.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/003`
- **Purpose:** Vectored I/O (`readv`/`writev`) test including multi-segment write at high offset.
- **Important symbols/config:** `offset=67M`, `chunksize=8k`, combined 7 segments (56 KiB), streamOptimized excluded.
- **Dependencies:** `qemu-io` vector commands, common harness/filter.
- **Integration role:** Covers `bdrv_aio_readv/bdrv_aio_writev`-style scatter/gather path.
- **Risks/study notes:** Single vectored shape; does not vary segment counts/alignment extensively.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/003.out`
- **Purpose:** Golden output for vectored I/O workflow.
- **Important symbols/config:** Confirms exact 56 KiB transfer at `70254592` offset.
- **Dependencies:** Filtered throughput/timing placeholders.
- **Integration role:** Regression check for vector request assembly and data path.
- **Risks/study notes:** Does not assert inter-segment data content beyond pattern command success.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/004`
- **Purpose:** Enforce image boundary checks for read/write/pread/pwrite/readv/writev.
- **Important symbols/config:** `size=128M`, `pre_offset=127M`, `past_offset=140M`; expects success just before boundary and I/O errors at/after overflow cases.
- **Dependencies:** Format allowlist (`raw qcow qcow2 qed vdi vmdk vhdx luks`), common harness.
- **Integration role:** Contract test for bounds enforcement in block layer and format drivers.
- **Risks/study notes:** Error text is generic (`Input/output error`); validates failure presence, not errno specificity.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/004.out`
- **Purpose:** Expected success/failure matrix for boundary scenarios.
- **Important symbols/config:** First 1 MiB boundary-adjacent ops succeed; crossing or starting beyond end fails.
- **Dependencies:** No filtering on failing lines; exact messages can be sensitive.
- **Integration role:** Guards against silent extension or OOB reads/writes.
- **Risks/study notes:** If future semantics allow EOF-zero reads, expected output would need explicit policy update.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/005`
- **Purpose:** Validate creation and basic I/O on very large sparse images (5000G).
- **Important symbols/config:** Linux-only, raw requires `_require_large_file 5T`, vpc skipped.
- **Dependencies:** `qemu-img` large-size support, filesystem sparse-file capability, common helpers.
- **Integration role:** Regression for historical large-size creation bug and 64-bit size handling.
- **Risks/study notes:** Only tiny read/write probes; does not stress metadata near high offsets.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/005.out`
- **Purpose:** Expected output for 5TB-class image creation and 4KiB I/O.
- **Important symbols/config:** Size printed as `5368709120000` bytes validates parsing/serialization.
- **Dependencies:** Creation line can vary by backend options if harness changes.
- **Integration role:** Oracle for large-geometry acceptance.
- **Risks/study notes:** Success does not imply robust long-run I/O across full LBA range.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/007`
- **Purpose:** Reproduce/guard qcow2 refcount corruption around many internal snapshots.
- **Important symbols/config:** qcow2-only; disallow low `refcount_bits` and `data_file`; loop `savevm test-1..10`; `_check_test_img`.
- **Dependencies:** Full QEMU (`$QEMU -monitor stdio savevm`), `qemu-img check`.
- **Integration role:** Metadata integrity test combining snapshot creation and consistency check.
- **Risks/study notes:** Uses tiny 1M image; validates structural consistency, not payload correctness per snapshot.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/007.out`
- **Purpose:** Golden sequence for 10 internal snapshots and clean check.
- **Important symbols/config:** Terminal criterion: `No errors were found on the image.`
- **Dependencies:** Depends on check tool wording.
- **Integration role:** Confirms no refcount table corruption under repeated snapshot insertion.
- **Risks/study notes:** Wording changes in checker may cause false diffs.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/008`
- **Purpose:** Baseline asynchronous command path (`aio_read`/`aio_write`) over full image.
- **Important symbols/config:** Same 128M scope as `001` but AIO command variants.
- **Dependencies:** `qemu-io` AIO support, common harness/filter.
- **Integration role:** Separates async code path regressions from sync path tested in `001`.
- **Risks/study notes:** Serialized commands; not a concurrency stress test.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/008.out`
- **Purpose:** Expected output for async full-image read/write/read verify.
- **Important symbols/config:** Same transfer totals as sync baseline, filtered timings.
- **Dependencies:** filter normalization.
- **Integration role:** Comparator for async functional parity.
- **Risks/study notes:** Does not expose race bugs without overlapping requests.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/009`
- **Purpose:** “Nolan I” corruption regression: free-cluster accounting correctness.
- **Important symbols/config:** 6G image; sparse writes at `4k`, `2048k`, `9M`; pattern read over `2044k..+8k`; `_check_test_img`.
- **Dependencies:** common harness/filter; format generic minus streamOptimized.
- **Integration role:** Metadata consistency guard after nontrivial sparse write pattern.
- **Risks/study notes:** Scenario-specific; may not catch other allocator edge patterns.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/009.out`
- **Purpose:** Golden transcript for Nolan I sequence.
- **Important symbols/config:** Confirms expected offsets and clean image check.
- **Dependencies:** checker message stability.
- **Integration role:** Detects allocator regressions that manifest as check errors.
- **Risks/study notes:** Read verifies only small region near crafted area.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/010`
- **Purpose:** “Nolan II” corruption regression: wrong used-cluster handling.
- **Important symbols/config:** 6G image; mixed pattern writes (`165`, `99`) at separated offsets with overlap-sensitive readback.
- **Dependencies:** same harness/fmt gating as `009`.
- **Integration role:** Companion to `009`, targeting different allocator/refcount failure mode.
- **Risks/study notes:** Narrow synthetic pattern; useful historically, limited breadth.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/010.out`
- **Purpose:** Expected results for Nolan II crafted writes and verification.
- **Important symbols/config:** Exact offsets (`65536`, `8388608`, `2093056`) matter for trigger geometry.
- **Dependencies:** filtered speed lines.
- **Integration role:** Stable oracle for known corruption regression signature.
- **Risks/study notes:** If cluster geometry defaults change, scenario sensitivity may shift.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/011`
- **Purpose:** Test overlapping AIO writes on near-same cluster to catch corruption/race issues.
- **Important symbols/config:** Loop 10 times; offsets `off1=i*1MiB`, `off2=off1+512`; masks actual completion order via `sed`.
- **Dependencies:** `qemu-io aio_write`, common filter, `sed` post-filter.
- **Integration role:** Concurrency/race regression guard with post-run `_check_test_img`.
- **Risks/study notes:** Masks ordering intentionally; validates integrity not determinism.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/011.out`
- **Purpose:** Golden output for overlapping AIO sequence.
- **Important symbols/config:** Offsets normalized to `XXX` to avoid nondeterministic ordering failures.
- **Dependencies:** sed replacement behavior is part of test contract.
- **Integration role:** Ensures two writes per iteration complete and image remains check-clean.
- **Risks/study notes:** Could miss subtle data-order semantics bugs if integrity remains superficially valid.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/012`
- **Purpose:** Regression test for opening/reading read-only images.
- **Important symbols/config:** file-proto only; chmod `a-w` on `TEST_IMG_FILE`; `qemu-io -r`.
- **Dependencies:** `common.rc` compatibility shim for `TEST_IMG_FILE`.
- **Integration role:** Protects open-path behavior when write permission is absent.
- **Risks/study notes:** Only tests read command; does not assert write rejection explicitly.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/012.out`
- **Purpose:** Expected output for read-only open/read success.
- **Important symbols/config:** No output for chmod step; 512-byte read success is key.
- **Dependencies:** permission model of host FS.
- **Integration role:** Oracle for regression fixed by referenced commit.
- **Risks/study notes:** Can be environment-sensitive if permissions are virtualized unusually.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/013`
- **Purpose:** Pattern test on qcow/qcow2 for empty and compressed images (4k clusters), including odd offsets.
- **Important symbols/config:** Imports `common.pattern`; `TEST_OFFSETS="0 4294967296"`, `CLUSTER_SIZE=4096`, operations via `io_test`.
- **Dependencies:** `qemu-img convert -c` for compression; Linux+file protocol constraints.
- **Integration role:** Broad functional matrix across read/write/readv/writev and compression boundaries.
- **Risks/study notes:** No `.out` shown here; interpretation depends on helper-generated prints and check outputs.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/014`
- **Purpose:** More complex qcow2 pattern test including internal snapshots plus I/O patterns.
- **Important symbols/config:** qcow2-only, no `data_file`; uses `io_test2` then 3 snapshots (`test1..test3`) with repeated `io_test`.
- **Dependencies:** `common.pattern`, `qemu-img snapshot`, `_check_test_img`.
- **Integration role:** Stresses interaction of COW, snapshot metadata, and patterned access at low + 4GiB offsets.
- **Risks/study notes:** Snapshot loop depth fixed at 3; may miss scale-dependent metadata growth bugs.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/015`
- **Purpose:** Combined test for qcow2 refcount-table growth and snapshot correctness.
- **Important symbols/config:** `size=36M`, `CLUSTER_SIZE=1k` chosen to force refcount table expansion after snapshots; writes full-image patterns 123/165; snapshot switch/readback.
- **Dependencies:** qcow2 snapshots, `qemu-io aio_*`, `qemu-img snapshot -c/-a`, `_check_test_img`.
- **Integration role:** Explicitly targets metadata growth path plus snapshot data fidelity.
- **Risks/study notes:** Sensitive to cluster-size semantics; strong targeted regression coverage.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/015.out`
- **Purpose:** Expected output validating full 36MiB pattern writes/reads across two snapshots and clean check.
- **Important symbols/config:** Two full-size read verifications (snap1/snap2) are core signal.
- **Dependencies:** filtered performance lines.
- **Integration role:** Confirms both snapshot content and structural integrity.
- **Risks/study notes:** No explicit reopen between snapshot ops; in-process behavior focus.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/017`
- **Purpose:** Validate backing-file read semantics with mixed allocated/unallocated regions.
- **Important symbols/config:** Formats supporting backing chains; base image + overlay; `io`/`io_zero` patterns at offsets `0` and `4GiB`.
- **Dependencies:** `common.pattern` helpers, backing creation via `_make_test_img -b -F`.
- **Integration role:** Core backing-chain functional test for mixed source-of-truth sectors.
- **Risks/study notes:** Very verbose output because helper emits per-chunk operations; complexity hides failures unless diffs are inspected carefully.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/017.out`
- **Purpose:** Golden trace for base fill, overlay fill, and merged read expectations.
- **Important symbols/config:** Pattern labels (`pattern 0/1/128`) encode data origin; multiple `_check_test_img` success points.
- **Dependencies:** helper output format from `common.pattern`.
- **Integration role:** High-confidence regression oracle for backing read resolution correctness.
- **Risks/study notes:** Output length increases maintenance cost when helper formatting changes.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/018`
- **Purpose:** Test `qemu-img convert` flattening/merging of backing data into standalone image.
- **Important symbols/config:** Base + overlay setup similar to `017`, then `qemu-img convert -f/-O` from overlay to new target and read verification.
- **Dependencies:** `common.pattern`, conversion path in `qemu-img`.
- **Integration role:** Ensures convert materializes effective guest-visible data correctly across chain.
- **Risks/study notes:** Does not inspect allocation sparseness post-convert, only correctness of reads.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/018.out`
- **Purpose:** Expected end-to-end transcript for backing merge via convert.
- **Important symbols/config:** Confirms base+overlay patterns are both visible after conversion and image check passes.
- **Dependencies:** relies heavily on stable helper print structure.
- **Integration role:** Regression oracle for flattening correctness.
- **Risks/study notes:** Similar verbosity and maintenance risk as `017.out`.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/019`
- **Purpose:** Ensure convert-to-overlay with backing file does **not** copy backing clusters while preserving read correctness.
- **Important symbols/config:** `CLUSTER_SIZE=65536`; tests both `-B` and `-o backing_file=` styles; uses `is_allocated` assertions on backing regions.
- **Dependencies:** `common.pattern` helpers `io_pattern`, `is_allocated`, `io_zero`; `qemu-img convert`.
- **Integration role:** Critical semantic/performance test: correctness plus sparseness/allocation behavior.
- **Risks/study notes:** Backing option API compatibility is explicitly covered; good migration safety net for CLI behavior changes.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/019.out`
- **Purpose:** Golden output proving no allocation (`0/65536`) for backing clusters after conversion in both option modes.
- **Important symbols/config:** Distinct patterns 42/43 demonstrate source distinction; repeated successful read matrix and clean checks.
- **Dependencies:** `is_allocated` output formatting.
- **Integration role:** Strong oracle for non-copying backing cluster semantics.
- **Risks/study notes:** Long output; primary high-value lines are allocation checks and final integrity messages.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/020`
- **Purpose:** Comprehensive `qemu-img commit` behavior test: normal commit to backing, injected failure path, and relative/absolute backing-name resolution.
- **Important symbols/config:** Multi-phase flow with cleanup/recreate; ENOSPC injection via `blkdebug` JSON backing; subdirectory chain commit tests with `-b` variants.
- **Dependencies:** `common.pattern`, `qemu-img commit`, `qemu-io`, JSON block graph support (`blkdebug` + `file`).
- **Integration role:** High-coverage commit semantics test spanning data propagation, failure handling, and path resolution edge cases.
- **Risks/study notes:** Complex control flow and many temporary images increase brittleness; comments document intentional behavior choices (relative path resolution policy).

