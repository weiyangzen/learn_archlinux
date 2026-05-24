# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/034

Source group: `group-036872-46c350587321`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/034`
- **Purpose:** Regression test for `bdrv_pwrite_zeroes` behavior with backing files (copy-on-write + zero writes).
- **Important symbols/config:** `CLUSTER_SIZE=4k`, base image `128M`, overlay `6G`; targeted `write -z` ranges (`64k..256k`, `513k..13k`) plus overwrite/re-zero sequences.
- **Dependencies:** `common.rc`, `common.filter`, `qemu-io`, `_check_test_img`; format gates (`qcow/qcow2/vmdk/qed`) and protocol/OS gates.
- **Integration role:** Validates zero cluster semantics across backing-chain transitions and partial overwrites.
- **Risks:** Sensitive to format/subformat behavior; some VMDK subformats explicitly excluded.
- **Study notes:** Compare with test 154 (called out in comment) for broader zero-write coverage.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/034.out`
- **Purpose:** Golden output for 034.
- **Important signals:** Confirms expected byte counts and pattern checks before/after overwrite and re-zero phases; final image check clean.
- **Dependencies:** Output filtering masks timing/throughput variability (`X`, `XX:XX`).
- **Integration role:** CI oracle for semantic correctness of zero/COW operations.
- **Risks:** If filters change, output stability may break even without functional regression.
- **Study notes:** Pattern windows in “verifying patterns (3/4/5)” encode the actual contract.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/035`
- **Purpose:** Stress parallel AIO writes across many offsets to exercise qcow2 L2 cache pressure.
- **Important symbols/config:** `size=6G`, `CLUSTER_SIZE=512`; `generate_requests()` emits 3 `aio_write` ops per MiB for `0..63`.
- **Dependencies:** qcow2-only; `generic` protocol; `qemu-io`, `sed` output normalization.
- **Integration role:** Concurrency/cache-regression guard for metadata handling under many in-flight writes.
- **Risks:** Mostly metadata stress, limited data-verification depth (only `_check_test_img`).
- **Study notes:** Offset redaction (`bytes at offset XXX`) indicates ordering is intentionally nondeterministic.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/035.out`
- **Purpose:** Expected output for 035 stress run.
- **Important signals:** Long sequence of 512-byte writes, no structural errors on check.
- **Dependencies:** Heavily filtered/normalized to remain deterministic.
- **Integration role:** Ensures concurrent AIO sequence completes and image remains consistent.
- **Risks:** Does not directly validate payload patterns.
- **Study notes:** Good candidate to pair with deeper data validation if extending coverage.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/036`
- **Purpose:** Tests qcow2 feature-bit handling (unknown incompatible/autoclear bits, feature table interactions, repair path).
- **Important symbols/config:** Uses `qcow2.py` to set/delete header extensions (`0x6803f857` feature table), set bits 61/62/63, and inject named features via binary `printf`.
- **Dependencies:** `common.pattern` + qcow2 helper tools; excludes `compat=0.10`, small cluster sizes, and `data_file`.
- **Integration role:** Verifies `qemu-img info/check` rejection logic and repair semantics for unknown feature flags.
- **Risks:** Binary extension payload construction is brittle; table layout assumptions are low-level.
- **Study notes:** Distinguishes behavior when feature names are known via table vs unknown raw bitmasks.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/036.out`
- **Purpose:** Golden output for qcow2 feature-bit scenarios.
- **Important signals:** Expected open failures with specific unsupported-feature messages; autoclear unknown bit gets cleaned by repair.
- **Dependencies:** Message text is part of contract (feature names and hex masks).
- **Integration role:** Confirms user-facing diagnostics plus post-repair header state.
- **Risks:** Error-message wording changes can cause churn.
- **Study notes:** Note that feature table remains present after repair, but autoclear bit list is emptied.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/037`
- **Purpose:** COW correctness test from backing files with varied write spans (single-cluster, two-cluster, multi-cluster).
- **Important symbols/config:** `CLUSTER_SIZE=4k`; `backing_io()` deterministic per-sector pattern function; overlay writes with `0x77/0x88/0x99`.
- **Dependencies:** `qemu-io`, multi-format backing support, filtered output.
- **Integration role:** Checks that partial writes allocate/merge correctly while untouched regions read through to backing data.
- **Risks:** High output volume; pattern generator correctness is foundational.
- **Study notes:** Useful as baseline when debugging COW boundary bugs.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/037.out`
- **Purpose:** Expected transcript for 037.
- **Important signals:** Interleaved writes/reads validate overwritten vs inherited sectors; final check passes.
- **Dependencies:** Filtered throughput/timing.
- **Integration role:** Regression oracle for COW at multiple allocation granularities.
- **Risks:** Large logs can hide subtle mismatch if not diffed carefully.
- **Study notes:** The read phases map directly to each scenario block in script.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/038`
- **Purpose:** AIO variant of COW-from-backing stress with concurrent overlapping writes across large clusters.
- **Important symbols/config:** `CLUSTER_SIZE=2M`; `overlay_io()` emits crossing-boundary `aio_write`s and reverse-order overwrites; `verify_io()` checks mixed source/overlay expectations.
- **Dependencies:** Linux-only; formats `qcow2`/`qed`; heavy `sed/paste/sort` normalization.
- **Integration role:** Concurrency + boundary correctness test for asynchronous COW updates.
- **Risks:** Complex synthesized workload; nondeterministic completion order masked by sorting.
- **Study notes:** `verify_io()` logic captures expected precedence of later writes and untouched backing regions.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/038.out`
- **Purpose:** Golden output for 038 concurrent COW/AIO scenario.
- **Important signals:** Massive backing initialization, normalized concurrent write phase, then extensive deterministic read verification, clean check.
- **Dependencies:** Stable due to aggressive output filtering.
- **Integration role:** Confirms end-state consistency despite highly concurrent writes.
- **Risks:** Runtime-heavy; failures may be hard to localize without script phase mapping.
- **Study notes:** Focus on verify section offsets around 2MB and 4MB boundaries.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/039`
- **Purpose:** qcow2 lazy refcount behavior: dirty-bit lifecycle, crash/recovery, runtime toggling, commit interaction.
- **Important symbols/config:** `compat=1.1,lazy_refcounts=on/off`; forced kill via `sigraise KILL`; header check on `incompatible_features`; `_check_test_img -r all`.
- **Dependencies:** writethrough cache mode enforced; no external `data_file`.
- **Integration role:** Validates crash-consistency model and automatic/manual repairs for lazy refcounts.
- **Risks:** Signal/kill-based tests may be timing-sensitive across environments.
- **Study notes:** Strongly documents semantics difference between `lazy_refcounts=on` (dirty bit set) vs `off`.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/039.out`
- **Purpose:** Expected output for lazy-refcount scenarios.
- **Important signals:** Dirty images show `incompatible_features [0]` and refcount errors; repair clears dirty bit and preserves data.
- **Dependencies:** Includes expected “Killed” harness message from intentional process termination.
- **Integration role:** Golden evidence for recovery path correctness and runtime setting changes.
- **Risks:** Error text/detail could shift with checker changes.
- **Study notes:** Commit-to-backing case verifies both top and base headers remain clean afterward.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/040`
- **Purpose:** Comprehensive Python QMP test suite for `block-commit` behavior.
- **Important symbols/config:** Core class `ImageCommitTestCase`; key flows `wait_for_complete()`, `run_commit_test()`, node-name vs filename parameters; multiple subclasses for topology, errors, filters, overridden backing.
- **Dependencies:** `iotests` framework, QMP events (`BLOCK_JOB_*`, `JOB_STATUS_CHANGE`), `blkdebug`, `qemu-img`, `qemu-io`.
- **Integration role:** Major API/behavior regression coverage for commit jobs (success paths, validation errors, hot-unplug, permissions, on-error policies).
- **Risks:** Event-order assumptions are strict; graph manipulation tests are sensitive to internal block graph semantics.
- **Study notes:** `TestErrorHandling` is especially valuable for understanding `on_error` handling in active vs intermediate commit.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/040.out`
- **Purpose:** Summary output for test 040.
- **Important signals:** `Ran 65 tests`, `OK`.
- **Dependencies:** unittest-style harness output.
- **Integration role:** Confirms broad commit suite passes.
- **Risks:** No per-test detail unless rerun with verbose/failure logs.
- **Study notes:** Use source classes for scenario-level interpretation.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/041`
- **Purpose:** Large Python suite for image mirroring (`drive-mirror`/`blockdev-mirror`) including filters, quorum repair, permission edge cases, read/write error policies.
- **Important symbols/config:** Multiple classes (`TestSingleDrive`, `TestSingleBlockdev`, `TestReadErrors`, `TestWriteErrors`, `TestRepairQuorum`, `TestFilters`, etc.); extensive QMP event/state checks.
- **Dependencies:** `iotests`, `qemu_img[_map]`, `qemu_io`, `blkdebug`, NBD server, optional features (`quorum`, `throttle`, `copy-on-read`).
- **Integration role:** Core regression surface for mirror jobs: completion/cancel/pause, speed/granularity, graph replacement (`replaces`), and consistency constraints.
- **Risks:** High complexity and many feature gates; subtle block-graph permission changes can break expected outcomes.
- **Study notes:** `TestOrphanedSource` and `TestReplaces` are good references for modern blockdev graph semantics.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/041.out`
- **Purpose:** Summary output for mirror suite.
- **Important signals:** `Ran 107 tests`, `OK`.
- **Dependencies:** unittest aggregate.
- **Integration role:** Indicates wide mirror behavior coverage currently green.
- **Risks:** Aggregate output hides which subdomains are most fragile.
- **Study notes:** Pair with class-level reading for targeted debugging.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/042`
- **Purpose:** Validates `qemu-img` operations on zero-length images.
- **Important symbols/config:** create size `0`, convert (normal/compressed), rebase (`-u` and normal), post-op `_check_test_img`.
- **Dependencies:** formats `qcow2/qed`; `qemu-img` and common harness.
- **Integration role:** Ensures zero-size edge cases do not corrupt metadata or fail unexpectedly.
- **Risks:** Limited to a small command set; runtime behavior for other ops not covered.
- **Study notes:** Compression branch is qcow2-only guard.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/042.out`
- **Purpose:** Golden output for zero-size image ops.
- **Important signals:** All phases report “No errors were found on the image.”
- **Dependencies:** Minimal filtered output.
- **Integration role:** Regression oracle for zero-size handling.
- **Risks:** Does not verify payload (size is zero).
- **Study notes:** Straightforward health check test.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/043`
- **Purpose:** Tests `qemu-img info --backing-chain` infinite-loop detection and finite chain reporting.
- **Important symbols/config:** Constructs self-loop, parent-loop, ancestor-loop via `rebase -u`; then valid length-3 chain; checks human and JSON output.
- **Dependencies:** `qcow2/qed`; `grep -v` to normalize backing format differences.
- **Integration role:** Guards against recursive chain traversal bugs and validates reporting paths.
- **Risks:** Relies on specific error wording for loop detection.
- **Study notes:** Good reference for crafting pathological backing graphs.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/043.out`
- **Purpose:** Expected output for loop detection and finite chain cases.
- **Important signals:** Explicit infinite-loop errors and successful human/JSON chain dumps.
- **Dependencies:** Format placeholder `IMGFMT`, filtered paths.
- **Integration role:** Confirms both error and normal introspection behavior.
- **Risks:** JSON field changes can impact matching.
- **Study notes:** Includes representative chain metadata fields (`dirty-flag`, `cluster-size`, backing filenames).

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/044`
- **Purpose:** Python test for qcow2 large refcount-table growth behavior.
- **Important symbols/config:** Manual `preallocate()` rewrites qcow header/L1/L2/refcount structures at fixed offsets with `cluster_size=512`; then write at `3800M` and `qemu-img check`.
- **Dependencies:** `qcow2` helper module (`QcowHeader`), struct packing, iotests.
- **Integration role:** Exercises deep metadata expansion path that typical create/write flows may not hit.
- **Risks:** Very low-level handcrafted layout is brittle and assumes qcow2 internals.
- **Study notes:** Valuable for understanding on-disk table layout relationships.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/044.out`
- **Purpose:** Output oracle for refcount-growth test.
- **Important signals:** `qemu-img check` clean; allocation stats and image end offset printed; `Ran 1 tests OK`.
- **Dependencies:** check/log formatting.
- **Integration role:** Confirms metadata growth path preserves consistency.
- **Risks:** Single-case coverage; may miss variant layouts.
- **Study notes:** Allocation percentage can be used as rough sanity indicator for preallocation model.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/045`
- **Purpose:** Tests monitor fd passing APIs (`add-fd/remove-fd/query-fdsets/getfd/closefd`) including SCM_RIGHTS runtime add.
- **Important symbols/config:** `TestFdSets` preloads fdsets with different IDs and opaque names; `TestSCMFd` sends fd over UNIX SCM.
- **Dependencies:** `iotests.VM` monitor helpers (`add_fd`, `send_fd_scm`), raw images.
- **Integration role:** Regression coverage for QMP fd lifecycle and validation errors.
- **Risks:** Platform/socket behavior can affect SCM fd tests.
- **Study notes:** Good practical examples of fdset ordering and error text expectations.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/045.out`
- **Purpose:** Summary output for fdset/getfd suite.
- **Important signals:** `Ran 11 tests`, `OK`.
- **Dependencies:** unittest output.
- **Integration role:** Confirms QMP fd management API behavior is stable.
- **Risks:** No detailed per-case logging in `.out`.
- **Study notes:** Inspect source methods for exact protocol semantics.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/046`
- **Purpose:** Stress test for concurrent qcow2 cluster allocations with overlapping writes/discards/zeroing/compressed clusters.
- **Important symbols/config:** `CLUSTER_SIZE=64k`; `overlay_io()` uses `blkdebug` breakpoints (`break/write_aio`, `wait_break`, `resume`) across many crafted scenarios; compat-aware discard expectations in `verify_io()`.
- **Dependencies:** qcow2-only; excludes `data_file`; relies on `blkdebug::` transport and `qemu-img info -U` compat check.
- **Integration role:** High-value race/regression test for allocation + L2 update ordering under concurrency.
- **Risks:** Very intricate; expected “undefined content” region indicates intentionally non-deterministic data in one window.
- **Study notes:** Includes nuanced behavior difference between qcow2 v2 (`compat 0.10`) and v3+ for discard semantics.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/046.out`
- **Purpose:** Golden output for concurrent allocation race scenarios.
- **Important signals:** Repeated `blkdebug` suspend/resume events, normalized write/discard outputs, extensive final read verification, clean check.
- **Dependencies:** Strong output normalization to avoid nondeterministic offsets/sizes.
- **Integration role:** Oracle for correctness under forced interleavings.
- **Risks:** Large output volume; failures require mapping to scenario block in script.
- **Study notes:** Verify section directly encodes expected final state per crafted race.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/047`
- **Purpose:** Regression for historical corruption fix (commit `b7ab0fea`) around discard/overwrite sequencing.
- **Important symbols/config:** Scripted command sequence writes patterns, discards `320k..128k`, then overwrite/read checks.
- **Dependencies:** qcow2 + generic protocol; `qemu-io`, `_check_test_img`.
- **Integration role:** Protects against data corruption reintroduction in specific overlap pattern.
- **Risks:** Narrow scenario; only one corruption pattern covered.
- **Study notes:** Small, focused test ideal for bisect validation.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/047.out`
- **Purpose:** Expected output for regression scenario.
- **Important signals:** Command sequence executes with expected byte counts; pattern reads succeed; image check clean.
- **Dependencies:** filtered throughput/timing.
- **Integration role:** Confirms the targeted corruption case remains fixed.
- **Risks:** Output alone does not explain underlying metadata transitions.
- **Study notes:** Correlate read windows to overwritten + discarded zones.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/048`
- **Purpose:** `qemu-img compare` functional checks across identical images, size mismatches, content mismatches, and unaligned mismatch offsets.
- **Important symbols/config:** Helper `_compare()` prints compare exit code; supports `raw/qcow2/qed/luks`; uses second image copy `TEST_IMG2`; zero-fill after resize before compare.
- **Dependencies:** `common.rc`, `common.filter`, `common.pattern`, `qemu-img`, `qemu-io`; excludes `data_file`.
- **Integration role:** Verifies compare CLI semantics (`-q`, `-s`) and mismatch detection behavior.
- **Risks:** Excerpt ends without `.out` companion here, so expected textual oracle is not visible in this work item.
- **Study notes:** Exit codes are key contract; this test is more about return status policy than verbose output formatting.

