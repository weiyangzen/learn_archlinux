# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/263

Source group: `group-036882-503b908979dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/257.out`
- **Purpose:** Golden output for a large backup/bitmap semantics matrix: `sync` modes (`bitmap`, `full`, `top`) crossed with `bitmap-mode` (`never`, `on-success`, `always`) and failure timing (none/simulated/intermediate).
- **Important symbols/config:** QMP `blockdev-backup`, `block-dirty-bitmap-*`, `job-finalize`, `job-cancel`; error injection via `blkdebug` (`read_aio`, `flush_to_disk` state machine); bitmap dirty-count assertions.
- **Dependencies:** QMP block job framework, dirty bitmap engine, `qemu_img compare`, iotests event filtering (`USECS/SECS` placeholders).
- **Integration role:** Behavioral oracle for backup+bitmap contract, especially post-failure bitmap state and API validation errors.
- **Risks:** Very brittle to message text/event ordering/count changes; any semantic tweak in bitmap merge/clear rules will require broad output updates.
- **Study notes:** Key invariants: `on-success` clears source bitmap only on success; `never` preserves it; `always` may clear/advance despite cancellation/failure depending on mode and progress. API section codifies strict argument legality per `sync` mode.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/258`
- **Purpose:** Reproduces edge timing between adjacent `block-commit` and `block-stream` jobs on a backing chain.
- **Important symbols/config:** `node()` graph builder, `find_graph_node()`, `test_concurrent_finish()`, throttle-group `tg`, `auto_finalize=False` commit, graph assertion via `x-debug-query-block-graph`.
- **Dependencies:** `iotests` Python harness (`VM`, `run_job`, `qmp_log`), QMP block jobs, debug graph introspection.
- **Integration role:** Protects graph-consistency when commit/stream complete nearly simultaneously.
- **Risks:** Timing-sensitive; relies on throttling and crafted writes to bias finish order.
- **Study notes:** Final assertion is structural: `node3` backing must become `node0` after the job sequence.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/258.out`
- **Purpose:** Expected transcript for the concurrent-finish scenarios.
- **Important symbols/config:** Two variants (“letting stream write” vs “letting commit write”), same job IDs (`commit`, `stream`), explicit `job-finalize` on commit.
- **Dependencies:** Event stream (`BLOCK_JOB_PENDING/COMPLETED`) ordering.
- **Integration role:** Verifies both completion order permutations remain valid.
- **Risks:** Output is order-sensitive; scheduler differences can break exact sequence.
- **Study notes:** One case shows stream completing after commit finalize path; the other shows stream completing before commit finalize.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/259`
- **Purpose:** Tests `qemu-img create` fallback path over NBD-backed target.
- **Important symbols/config:** `_supported_proto nbd`, initial 64M create, second create with `preallocation=metadata`.
- **Dependencies:** `common.rc/common.filter`, NBD protocol behavior (no resize support).
- **Integration role:** Guards generic image creation behavior when protocol node cannot grow.
- **Risks:** Depends on NBD resize capability assumptions; protocol feature changes may alter expected failure.
- **Study notes:** Intentional failure case confirms fallback does not silently succeed when resize is required.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/259.out`
- **Purpose:** Oracle for test 259.
- **Important symbols/config:** Successful qcow2 creation/info, then expected error: `Cannot grow NBD nodes`.
- **Dependencies:** `qemu-img` error text.
- **Integration role:** Locks in user-visible failure mode for unsupported NBD grow path.
- **Risks:** Error string churn can cause false diffs.
- **Study notes:** `disk size: unavailable` also confirms NBD-backed reporting nuance.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/260`
- **Purpose:** Validates temporary external snapshot + commit behavior with dirty bitmaps.
- **Important symbols/config:** `blockdev-snapshot-sync`, `block-commit`, bitmap persistence toggle, optional VM restart.
- **Dependencies:** QMP `query-block` dirty bitmap reporting, commit job events.
- **Integration role:** Ensures bitmaps stay on active node and survive expected flows, including restart for persistent bitmaps.
- **Risks:** Assumes single bitmap and cluster-size math (`count // 64K`) in logging.
- **Study notes:** Test enforces “snapshot node has no bitmap”; post-commit bitmap remains usable and continues tracking writes.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/260.out`
- **Purpose:** Expected outputs for three bitmap scenarios.
- **Important symbols/config:** Cases: non-persistent/no restart, persistent/no restart, persistent/restart.
- **Dependencies:** `BLOCK_JOB_READY` then `block-job-complete` then `BLOCK_JOB_COMPLETED`.
- **Integration role:** Confirms dirty-cluster counts evolve identically across persistence/restart variants where applicable.
- **Risks:** Event order assumptions.
- **Study notes:** Count progression `1 -> 2 -> 3` is the key invariant after snapshot+commit+extra write.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/261`
- **Purpose:** Deep qcow2 snapshot-table robustness/repair testing, including malformed extra metadata and oversize tables.
- **Important symbols/config:** Low-level helpers (`peek_file_be`, `poke_file`, `snapshot_table_entry_size`, `refblock0_allocate`), v2/v3 compat manipulation, handcrafted table entries.
- **Dependencies:** `qemu-img snapshot/check/amend/info`, binary patching utilities from iotests shell framework.
- **Integration role:** Regression shield for parser/repair logic around snapshot table limits and unknown extra data.
- **Risks:** Highly format-internal; fragile to qcow2 layout/repair policy changes.
- **Study notes:** Critical behaviors: v3 normalization to required extra fields, truncation of excessive extra metadata, dropping overhanging snapshots, and preserving max legal counts.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/261.out`
- **Purpose:** Oracle for all malformed snapshot-table and repair scenarios.
- **Important symbols/config:** Messages like “Too much extra metadata…”, “Snapshot table is too big”, forced repairs with `-r all`.
- **Dependencies:** Deterministic repair reporting (leaked clusters/corruptions counts).
- **Integration role:** Captures exact user-facing diagnostics and repair outcomes.
- **Risks:** Repair algorithms may legitimately change counts/messages.
- **Study notes:** Demonstrates recovery path from multiple simultaneous errors (table overflow + refcount issues) and final consistency checks.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/262`
- **Purpose:** Migration test with a layered filter-heavy block graph in an iothread.
- **Important symbols/config:** Block chain includes `copy-on-read`, `throttle`, `blkdebug`, `blkverify`, optional `quorum`; migration via FIFO exec URI.
- **Dependencies:** Linux FIFO, migration QMP events, blkverify requirement.
- **Integration role:** Ensures migration succeeds with nontrivial graph and iothread placement.
- **Risks:** Environment-sensitive (quorum availability, timing).
- **Study notes:** Test explicitly checks source reaches `postmigrate`, destination `running`, and both report `completed`.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/262.out`
- **Purpose:** Expected migration event trace.
- **Important symbols/config:** Source events include `setup/active/device/completed`; destination `active/completed`.
- **Dependencies:** Event ordering and query-status outputs.
- **Integration role:** Confirms complete migration state machine across both VMs.
- **Risks:** Minor ordering jitter could affect strict output.
- **Study notes:** Final status split (`postmigrate` vs `running`) is intentional and validated.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/263`
- **Purpose:** Regression test for encrypted qcow2 writes crossing cluster boundary between unallocated clusters.
- **Important symbols/config:** Two encryption modes (`luks`, legacy `aes`), 64K clusters, boundary write at `0xFE00` length `0x400`.
- **Dependencies:** `qemu-io` with secret object, `_require_working_luks`.
- **Integration role:** Protects COW/encryption correctness for split-boundary writes.
- **Risks:** Encryption backend behavior or defaults may alter performance/output formatting.
- **Study notes:** Core assertion is data isolation: only the targeted 1 KiB changes, surrounding ranges remain zero.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/263.out`
- **Purpose:** Oracle for LUKS and AES boundary-write checks.
- **Important symbols/config:** Read/write success counters over three verification ranges.
- **Dependencies:** Filtered throughput placeholders.
- **Integration role:** Verifies both encryption formats pass identical correctness checks.
- **Risks:** Mostly textual churn in perf lines.
- **Study notes:** Matching behavior between LUKS and AES is the regression target.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/264`
- **Purpose:** Tests reconnect behavior for NBD targets during running backup/mirror jobs.
- **Important symbols/config:** `reconnect-delay=10`, server down/up via `qemu_nbd_popen`, speed control and cancellation timing assertions.
- **Dependencies:** Python unittest (`QMPTestCase`), unix socket NBD server.
- **Integration role:** Ensures jobs survive transient disconnect and support prompt forced cancel.
- **Risks:** Timing-sensitive loops (`wait_limit`, sleeps), possible flakes on slow hosts.
- **Study notes:** Verifies both completion-after-reconnect and cancellation latencies.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/264.out`
- **Purpose:** Compact unittest result output.
- **Important symbols/config:** `Ran 3 tests` and `OK`.
- **Dependencies:** unittest runner.
- **Integration role:** Pass/fail gate for reconnect suite.
- **Risks:** No detailed trace; failures need rerun with verbosity.
- **Study notes:** Covers backup complete, mirror cancel, backup cancel paths.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/265`
- **Purpose:** Stress reverse-ordered async writes at sub-cluster granularity in qcow2.
- **Important symbols/config:** `cluster_size=4096`, many `aio_write` operations writing middle 2K in each 4K chunk from end to start.
- **Dependencies:** `qemu-io`, shell pipeline and `PIPESTATUS`.
- **Integration role:** Detects ordering/allocation bugs in partial cluster writes.
- **Risks:** Relies on verification grep output format.
- **Study notes:** Pattern expects `0/42/0` bytes per 1K/2K/1K segments across whole image.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/265.out`
- **Purpose:** Oracle showing successful write/verify pass.
- **Important symbols/config:** “Content verified.” marker.
- **Dependencies:** qemu-io verification behavior.
- **Integration role:** Confirms no data corruption under reverse-order subcluster writes.
- **Risks:** Minimal; mostly binary pass/fail.
- **Study notes:** Lack of per-block output is intentional due grep/filtering.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/266`
- **Purpose:** Exercises `blockdev-create` for VPC across valid/invalid size/option combinations.
- **Important symbols/config:** Cases for implicit/explicit defaults, `subformat` (`dynamic`/`fixed`), `force-size`, CHS-representability boundaries, maximum sizes.
- **Dependencies:** QMP `blockdev-create`, `blockdev-add` file protocol node, `img_info`.
- **Integration role:** Validates VPC creation semantics and error handling through block jobs.
- **Risks:** Depends on exact CHS geometry policy and max-size constants.
- **Study notes:** Includes both strict CHS failure and force-size override paths.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/266.out`
- **Purpose:** Oracle for all VPC creation scenarios.
- **Important symbols/config:** Successful job creation/dismiss cycles; expected failure “cannot be represented in CHS geometry”.
- **Dependencies:** `qemu-img info` output for resulting virtual sizes.
- **Integration role:** Locks in size mapping and boundary behavior, including zero-size and ~2 TB force-size max.
- **Risks:** Error text or reported sizing details may shift with implementation changes.
- **Study notes:** Failed CHS case leaves invalid/truncated file (`File too small for a VHD header`), which is part of expected behavior.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/267`
- **Purpose:** Maps which block nodes participate in internal snapshots (`savevm/loadvm/info snapshots`).
- **Important symbols/config:** Matrix over `-drive` and `-blockdev` topologies, filters, backing chains, and NBD export of backing node.
- **Dependencies:** HMP monitor commands, `virtio-blk`, copy-on-read driver, optional NBD server.
- **Integration role:** Documents/guards snapshot eligibility and vmstate storage node selection.
- **Risks:** Sensitive to block-layer node eligibility rules and snapshot implementation changes.
- **Study notes:** Key distinction: plain backing chain snapshots only on overlay; when backing is exported writable via NBD, backing gets snapshot too.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/267.out`
- **Purpose:** Expected transcript for internal snapshot node-participation matrix.
- **Important symbols/config:** Errors for protocol/raw-only nodes (“does not support snapshots”), success for qcow2-format nodes.
- **Dependencies:** Monitor error text and snapshot list formatting.
- **Integration role:** Confirms real user-visible behavior of snapshot commands under diverse topologies.
- **Risks:** Message wording changes can break output.
- **Study notes:** Explicitly proves overlay-only vs overlay+backing snapshot outcomes.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/268`
- **Purpose:** Regression for writes where required file alignment exceeds qcow2 cluster size.
- **Important symbols/config:** `CLUSTER_SIZE=2k`, open with `file.align=4k` via `blkdebug::`, write `512` bytes at offset `0`.
- **Dependencies:** `qemu-io`, qcow2 COW zero-fill path.
- **Integration role:** Ensures aligned backend constraints do not break small writes to unallocated clusters.
- **Risks:** Depends on block layer handling of no-fallback zero writes.
- **Study notes:** Motivated by prior commit behavior around COW area zeroing.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/268.out`
- **Purpose:** Oracle for alignment regression test.
- **Important symbols/config:** Single successful `wrote 512/512`.
- **Dependencies:** qemu-io output.
- **Integration role:** Pass condition is straightforward success without alignment failure.
- **Risks:** Low; minimal output surface.
- **Study notes:** Confirms the fix path is active.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/270`
- **Purpose:** Regression test for very large qcow2 write/allocation path around `INT_MAX` boundaries.
- **Important symbols/config:** 4G backing image, qcow2 with `cluster_size=2M` and external data file, data-file replaced by `null-co` JSON node, single write of `2^31 - 512` bytes at offset `768`.
- **Dependencies:** qcow2 allocation logic (`handle_alloc_space` implications), large L2 coverage with big clusters.
- **Integration role:** Ensures huge single-request writes do not overflow internal sizing/calculation logic.
- **Risks:** Platform/build constraints for very large operations; assumptions about split behavior on L2 boundaries.
- **Study notes:** Backing file is required to bypass a zero-write fallback path that would otherwise fail due range size.

## FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/270.out`
- **Purpose:** Oracle proving large-write regression is fixed.
- **Important symbols/config:** Successful 2 GiB-class write (`2147483136` bytes) and clean `qemu-img check`.
- **Dependencies:** qemu-io/qemu-img output.
- **Integration role:** Final evidence that oversized allocation/write scenario remains consistent and image-valid.
- **Risks:** Throughput placeholders are filtered; correctness hinges on byte count and `No errors were found`.
- **Study notes:** The exact byte count is the critical boundary condition near signed 32-bit limits.

