# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/021

Source group: `group-036871-2b8ce63e7a3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/020.out`
- **Purpose:** Golden output for commit/backing-chain behavior, including large-offset I/O (around 4 GiB), successful commit, and expected failure paths.
- **Important signals:** Repeated `pattern 0/1/128` reads/writes, `Image committed`, explicit `No space left on device` failure during injected-error commit, and subdirectory relative-backing commit checks.
- **Dependencies/integration:** Captures behavior of `qemu-img`, `qemu-io`, backing files, and blkdebug-style fault injection as test oracle.
- **Risks/study notes:** Very long output is placeholder-normalized (`X ops`, `XX:XX...`), so semantic lines (errors, map/commit messages, path checks) are the meaningful regression indicators.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/021`
- **Purpose:** Validates `qemu-io -P` rejects invalid pattern-byte arguments across multiple I/O commands.
- **Important symbols/config:** `INVALID_PATTERNS="-1 300 12m 4k route66"`, `TEST_OPS="writev read write readv aio_read aio_write"`, size `128M`.
- **Dependencies/integration:** Uses `common.rc/common.filter`; runs through `$QEMU_IO` and `_filter_qemu_io`.
- **Risks/study notes:** Broad matrix protects parser consistency across sync/vector/AIO command variants.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/021.out`
- **Purpose:** Golden output confirming every invalid pattern emits `is not a valid pattern byte`.
- **Important signals:** Exact per-op error text for all invalid tokens.
- **Integration role:** Locks user-visible CLI validation messaging/behavior.
- **Risks/study notes:** Any parse-rule change or message wording drift will break this baseline.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/022`
- **Purpose:** Tests snapshot VM-state style I/O (`write -b` / `read -b`) on qcow2 at normal and >4 GiB offsets.
- **Important symbols/config:** `TEST_OFFSETS="10485760 4294967296"`, `CLUSTER_SIZE=4096`, image `6G`.
- **Dependencies/integration:** Requires qcow2 snapshot support; uses `common.pattern` helpers (`io_test`, `_check_test_img`).
- **Risks/study notes:** Explicit 4 GiB offset guards 32-bit boundary regressions in VM-state paths.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/023`
- **Purpose:** qcow/qcow2 pattern and compression regression matrix across cluster sizes, offsets, and odd-alignment rewrites.
- **Important symbols/config:** `CLUSTER_SIZES="1024 4096 16384 65536"`, `TEST_OFFSETS="0 4294967296"`, ops `writev/read/write/readv`.
- **Dependencies/integration:** Uses `qemu-img convert -c` for compressed-image phase; `io_test/io_test2` from `common.pattern`.
- **Risks/study notes:** Covers compressed + odd-offset transitions where partial-cluster CoW logic often regresses.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/024`
- **Purpose:** Comprehensive rebase correctness suite for COW images.
- **Important symbols/config:** `CLUSTER_SIZE=65536`; tests include normal rebase, subdir relative paths, in-chain rebase with size mismatch, differing cluster sizes, and IO buffer limit case (2 MiB region handling).
- **Dependencies/integration:** Heavy `qemu-img rebase`, `qemu-io`, `qemu-img map`; relies on backing-chain manipulation helpers.
- **Risks/study notes:** High-value coverage for path resolution, allocation preservation, and boundary-copy logic during rebase.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/024.out`
- **Purpose:** Golden output for all rebase scenarios in test 024.
- **Important signals:** Correct post-rebase reads, backing-file path resolution, allocation maps, and successful 2 MiB copy-boundary case.
- **Integration role:** Oracle for data-preservation and allocation-layout invariants after rebase.
- **Risks/study notes:** `map` sections are especially important for verifying “unchanged data but wrong allocation” bugs.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/025`
- **Purpose:** Tests online image grow (`truncate`) and data/zero semantics after resize.
- **Important symbols/config:** `small_size=128MiB`, `big_size=384MiB`; LUKS special-case explicit zero write due truncate semantics.
- **Dependencies/integration:** Supports `raw qcow2 qed luks` over `file rbd nfs fuse`; uses `io_pattern`.
- **Risks/study notes:** Encodes format-specific expectation differences (notably LUKS) to avoid false assumptions about implicit zeroing.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/025.out`
- **Purpose:** Golden output for resize from 128 MiB to 384 MiB.
- **Important signals:** `length` before/after, preserved old data (`0xc5`), zeroed extended region on verification read.
- **Integration role:** Confirms user-visible resize behavior and reopen consistency.
- **Risks/study notes:** Placeholder throughput lines are irrelevant; size/value checks are key.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/026`
- **Purpose:** qcow2 error-path stress test using blkdebug fault injection for metadata/data/refcount/L1-growth flows.
- **Important symbols/config:** Event matrices (`l1_update`, `l2_*`, `refblock_*`, `cluster_alloc`, `l1_grow_*`), errno `{5,28}`, `once on/off`, VM-state writes (`-b`), plus leak-regression subtests.
- **Dependencies/integration:** Requires qcow2, blkdebug config generation, `writethrough/none` cache modes, `_check_test_img_ignore_leaks`.
- **Risks/study notes:** Critical for rollback integrity, leak prevention, and correctness under partial-write failures.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/026.out`
- **Purpose:** Golden output for 026 under default cache mode.
- **Important signals:** Expected I/O errors per injected event, occasional cache flush failure messages, and final `No errors were found on the image.`
- **Integration role:** Baseline for failure handling and metadata consistency checks.
- **Risks/study notes:** Distinguish expected command failures from image-corruption failures.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/026.out.nocache`
- **Purpose:** Alternate golden output for 026 with different cache behavior (`none` path).
- **Important signals:** Some cases (notably parts of `l2_update`) show successful writes with flush warnings where default output reports direct write failure.
- **Integration role:** Encodes cache-mode-dependent observable differences without changing end-state correctness.
- **Risks/study notes:** Useful to diagnose regressions that only reproduce under non-default cache settings.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/027`
- **Purpose:** Verifies sub-cluster allocating writes zero untouched bytes in the cluster.
- **Important symbols/config:** `cluster_size=65536`, sub-write at `offset=1024 size=2048`; pre-write to force metadata allocation.
- **Dependencies/integration:** Formats `vmdk qcow qcow2 qed` (excluding streamOptimized).
- **Risks/study notes:** Targets data-leak/stale-data risk from partial-cluster allocation paths.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/027.out`
- **Purpose:** Golden output for sub-cluster zeroing behavior.
- **Important signals:** Pattern read passes and explicit zero-check reads before/after sub-cluster region.
- **Integration role:** Confirms allocator zero-fill invariants.
- **Risks/study notes:** Small reads are intentional to catch byte-accurate leakage.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/028`
- **Purpose:** Tests overlays larger than backing files, including rebase, block-backup, and cross-backing-EOF reads.
- **Important symbols/config:** `image_size = 4GiB + 3*512`, smaller `base_size`, patterned writes near backing EOF, `drive_backup -n`.
- **Dependencies/integration:** Uses `common.qemu` monitor-driven VM flow, `qemu-img rebase`, backup job monitoring.
- **Risks/study notes:** Protects against hangs/incorrect data when backing EOF is inside a read request.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/028.out`
- **Purpose:** Golden output for smaller-backing-file behavior and block-backup parity.
- **Important signals:** Correct mixed pattern reads, zeroes beyond base EOF, successful backup job completion, and hex dump across EOF (`0x2a` then zeros).
- **Integration role:** Oracle for EOF semantics in both direct overlay reads and copied images.
- **Risks/study notes:** The final 32-byte cross-EOF read is the most diagnostic section.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/029`
- **Purpose:** qcow2 internal snapshot/VM-state edge-case tests.
- **Important symbols/config:** Cluster-size switches, huge VM-state offset write at `1T`, direct header mutation (`poke_file`) for `qcow2_snapshot_load_tmp()` L1-size handling.
- **Dependencies/integration:** qcow2-only; uses `qemu-img snapshot`, `convert -l`, and low-level header poking.
- **Risks/study notes:** Covers snapshot metadata robustness and very-large-offset state handling.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/029.out`
- **Purpose:** Golden output for snapshot load/apply and huge VM-state operations.
- **Important signals:** Successful write/read at 1 TiB offset and clean image checks.
- **Integration role:** Confirms no crash/corruption in these snapshot edge paths.
- **Risks/study notes:** Sparse output is expected; absence of errors is the key assertion.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/030`
- **Purpose:** Large Python QMP test suite for `block-stream` behavior, concurrency, errors, and API validation.
- **Important symbols/config:** Classes `TestSingleDrive`, `TestParallelOps`, `TestQuorum`, `TestSmallerBackingFile`, `TestEIO/ENOSPC`, `TestSetSpeed`; validates events (`BLOCK_JOB_*`, `JOB_STATUS_CHANGE`), overlap conflicts, `base/base_node`, `on_error`, and speed control.
- **Dependencies/integration:** Depends on `iotests` Python harness, `qemu_img`, `qemu_io`, VM/QMP helpers, and supported formats `qcow2/qed`.
- **Risks/study notes:** Core integration coverage for block-job graph locking and event semantics; failures here often indicate regressions in job framework, not only streaming logic.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/030.out`
- **Purpose:** Aggregate unittest result baseline for test 030.
- **Important signals:** `Ran 27 tests` and `OK`.
- **Integration role:** Confirms all block-stream sub-scenarios passed as a suite.
- **Risks/study notes:** Non-detailed output means debugging requires rerunning individual Python test methods.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/031`
- **Purpose:** Ensures qcow2 header rewrite/rebase preserves existing header extensions (including unknown ones).
- **Important symbols/config:** Loops over `compat=0.10` and `compat=1.1`; injects custom header extension `0x12345678`; rebase with and without backing info.
- **Dependencies/integration:** Requires qcow2 tooling (`qcow2.py`, `_qcow2_dump_header`, `qemu-img rebase`).
- **Risks/study notes:** Guards forward-compatibility and metadata preservation during header rewrite operations.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/031.out`
- **Purpose:** Golden header dumps proving extension persistence across rewrites.
- **Important signals:** Unknown extension remains present before/after rebase; expected extra extensions (feature table in v3, backing-format extension when backing is set).
- **Integration role:** Baseline for qcow2 metadata layout and extension ordering/content visibility.
- **Risks/study notes:** Header field deltas by compat version are intentional and should not be normalized away.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/032`
- **Purpose:** Regression test for draining in-flight AIO before image close (historical UAF/segfault prevention).
- **Important symbols/config:** Pre-alloc every other cluster, then `aio_write 0 4M` followed by `close`.
- **Dependencies/integration:** Generic format/protocol; relies on `qemu-io` close behavior and image check.
- **Risks/study notes:** Primarily a stability/lifetime test; pass criterion is completion + clean image, not content complexity.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/032.out`
- **Purpose:** Golden output for AIO-during-close test.
- **Important signals:** Large AIO write completes and image check passes.
- **Integration role:** Captures non-crash expected behavior under close-drain path.
- **Risks/study notes:** Any abrupt termination/hang would be the meaningful regression.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/033`
- **Purpose:** Validates aligned/misaligned `write zeroes` and `aio_write -z`, plus truncate-triggered misaligned zeroing path.
- **Important symbols/config:** Alignment variants (`512`, `4k`), command matrix (`write -z`, `aio_write -z`), pattern rewrites/checks, qcow2 truncate scenario with L1/L2 boundary setup.
- **Dependencies/integration:** Uses blkdebug/open indirection for alignment constraints; generic formats, with a qcow2+file-specific truncate assertion.
- **Risks/study notes:** Targets correctness where zero-write fallback/emulation can mishandle partial sectors or metadata updates.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/033.out`
- **Purpose:** Golden output for aligned/misaligned zero-write scenarios.
- **Important signals:** Pattern checks pass across all matrix permutations; final truncate-related read still matches expected data.
- **Integration role:** Ensures zeroing semantics remain consistent across sync/AIO and alignment modes.
- **Risks/study notes:** Repetition is intentional; each repeated block corresponds to a distinct command/alignment combination.

