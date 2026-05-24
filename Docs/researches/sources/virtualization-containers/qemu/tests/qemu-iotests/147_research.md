# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/147

Source group: `group-036877-2b1706a26dea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/146.out`
- **Purpose:** Golden output for iotest 146 validating VHD/VPC size detection and `qemu-img create` size behavior under different `force_size_calc` modes (`autodetect`, `current_size`, `chs`) plus `d2v` layout mapping.
- **Important symbols/config:** Section markers (`Testing VPC`, `Hyper-V`, `d2v`, `Image create`), extent-map JSON (`start/length/zero/data/offset`), and expected size differences (e.g., CHS-aligned vs current-size values).
- **Dependencies/integration role:** Used by qemu-iotests harness as a strict expected-output baseline for regression detection in image probing and mapping semantics.
- **Risks:** Output is highly format- and rounding-sensitive; small backend changes to size math or map reporting can cause expected-output churn.
- **Study notes:** `d2v` sections show dense 2 MiB data extents; created-image checks show that `force_size` changes apparent mapping size while default creation may include geometry-derived padding.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/147`
- **Purpose:** Python QMP test for NBD `blockdev-add` paths, covering external `qemu-nbd` and built-in QEMU NBD server, including inet/inet6/unix/fd transport and export naming.
- **Important symbols/config:** `NBDBlockdevAddBase.client_test()`, `blockdev_add_options()`, `flatten_sock_addr()`, port ranges (`NBD_PORT_START...`), and tests `test_inet*`, `test_unix`, `test_fd`, `test_inet_two_exports`.
- **Dependencies:** `iotests` framework, `qemu_img`, `qemu_nbd`, `qemu_nbd_early_pipe`, QMP commands (`nbd-server-start/add/stop`, `blockdev-add/del`, `getfd`), Unix sockets and optional IPv6 support.
- **Integration role:** Verifies that user-facing NBD URLs/options map to correct QMP block graph nodes and survive multi-export and FD-passing cases.
- **Risks:** Port race handling (`Address already in use`) is probabilistic; IPv6 test is environment-dependent and silently skipped when unavailable.
- **Study notes:** Good reference for constructing canonical `server` dictionaries and for validating `query-named-block-nodes` filename normalization.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/147.out`
- **Purpose:** Golden unittest summary for test 147.
- **Important symbols/config:** `Ran 9 tests`, `OK`.
- **Integration role:** Confirms all NBD transport/export scenarios passed in the reference environment.
- **Risks:** Minimal diagnostic value on failure type; only aggregate pass count.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/148`
- **Purpose:** Tests QMP `QUORUM_REPORT_BAD` event rate-limiting behavior under repeated I/O errors.
- **Important symbols/config:** `event_rate = 1000000000` (virtual ns), `read_pattern` variants (`quorum`, `fifo`), blkdebug injected read errors per child at sector `offset + i`.
- **Dependencies:** Quorum block driver, blkdebug config files, qtest clock stepping, `hmp_qemu_io` async reads.
- **Integration role:** Guards event throttling logic: repeated errors on same child are coalesced until timeout; distinct children still emit events.
- **Risks:** Timing-sensitive semantics rely on virtual clock stepping; behavioral differences in quorum read pattern (`fifo`) intentionally reduce observed error diversity.
- **Study notes:** `TestFifoQuorumEvents` subclasses behavior with only a `read_pattern` override, showing clean reuse of the same rate-limit assertions.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/148.out`
- **Purpose:** Golden unittest summary for quorum event-rate tests.
- **Important symbols/config:** `Ran 2 tests`, `OK`.
- **Integration role:** Confirms both `quorum` and `fifo` variants pass.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/149`
- **Purpose:** Large interoperability matrix test between QEMU `luks` driver and Linux `dm-crypt/cryptsetup` (both directions: cryptsetup-created and qemu-img-created volumes).
- **Important symbols/config:** `LUKSConfig` model, `test_once(config, qemu_img=...)`, 4 TiB sparse images to cross 32-bit sector boundaries, pattern writes at low/high offsets, multi-slot password handling, `unsupported_configs`, optional `LUKS_CONFIG` filter.
- **Dependencies:** Passwordless `sudo`, `cryptsetup`, `/dev/mapper`, `qemu-img`, `qemu-io`, base64 secrets, iotests logging/filters.
- **Integration role:** End-to-end validation of cipher/mode/ivgen/hash/keyslot compatibility and read/write correctness across implementation boundaries.
- **Risks:** Privileged/environment-heavy test (`sudo`, kernel crypto availability); backend crypto support differences can skip or fail subsets; very long runtime and output volume.
- **Study notes:** Includes explicit handling for unsupported cipher messages and slot-selection behavior (`first_password()`), making it a strong template for cross-stack crypto compatibility testing.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/149.out`
- **Purpose:** Reference transcript for test 149 showing command flow and successful pattern round-trips across many LUKS configs.
- **Important symbols/config:** Repeated phases (`Create`, `Format/Open`, write/read patterns `0xa7/0x13/0x91/0x5e`, `Close/Delete`) and explicit skips for unsupported configs.
- **Integration role:** Acts as auditable evidence that both dm-crypt and QEMU can decrypt each other’s outputs for tested parameter combinations.
- **Risks:** Extremely large golden file is brittle and hard to diff; performance fields are masked (`X`, `XX:XX`) to reduce nondeterminism.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/150`
- **Purpose:** Shell test ensuring `qemu-img convert -S 0` produces fully allocated output, contrasted with sparse conversion (`-S 512`).
- **Important symbols/config:** `img_size=1048576`, source is `null-co` JSON (`read-zeroes=true`), mapping checked with `qemu-img map`.
- **Dependencies:** iotests shell helpers (`common.rc`, `common.filter`), Linux/file protocol, formats `raw` and `qcow2`.
- **Integration role:** Regression guard for sparsification/allocation behavior in `qemu-img convert`.
- **Risks:** Allocation visibility differs by format and backend semantics (seen in distinct raw vs qcow2 expected maps).
- **Study notes:** Nice minimal reproducer for `-S` semantics without requiring real input data files.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/150.out.qcow2`
- **Purpose:** Expected output for test 150 in qcow2 mode.
- **Important symbols/config:** Sparse conversion shows no mapped extents; non-sparse (`-S 0`) maps full `0x100000`.
- **Integration role:** Encodes qcow2-specific allocation expectation.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/150.out.raw`
- **Purpose:** Expected output for test 150 in raw mode.
- **Important symbols/config:** Sparse conversion still maps initial `0x1000`; non-sparse maps full `0x100000`.
- **Integration role:** Encodes raw-specific behavior difference versus qcow2.
- **Risks:** Platform/filesystem behavior can influence raw hole punching/allocation reporting.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/151`
- **Purpose:** Comprehensive active mirroring tests (`blockdev-mirror`, `copy_mode=write-blocking`) including conflict handling, unaligned writes, and throttled source with NBD-exported external load.
- **Important symbols/config:** `TestActiveMirror.doActiveIO()`, READY/COMPLETE sequencing, `potential_writes_in_flight` gate for strict image comparison, conflict scenario with blkdebug breaks (`A/B`), throttle-group IOPS classes (`16`, `1024`) and NBD export stress.
- **Dependencies:** QMP/QTest clock stepping, `qemu-io` (including popen background), NBD server/export, throttle filter, block job APIs.
- **Integration role:** Protects correctness and liveness of active mirror under concurrent writes and edge timing windows (including pre-job/graph insertion race).
- **Risks:** Highly timing-sensitive; some assertions infer progress from `query-jobs` deltas and virtual-clock scheduling, which can be fragile with behavioral changes.
- **Study notes:** Especially valuable for understanding mirror conflict-resolution logic and for reproducing deadlock/segfault regressions in active-write paths.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/151.out`
- **Purpose:** Golden unittest summary for active mirror suite.
- **Important symbols/config:** `Ran 7 tests`, `OK`.
- **Integration role:** Confirms both basic active I/O and throttled/NBD race scenarios pass.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/152`
- **Purpose:** Verifies `drive-mirror` correctness when source size is smaller/unaligned relative to mirror granularity (`65536`), with and without writes after READY.
- **Important symbols/config:** Source size `512` bytes, `granularity=65536`, tests `test_unaligned` and `test_unaligned_with_update`, post-mirror size equality assertion.
- **Dependencies:** `qemu_img`, QMP `drive-mirror`, `hmp_qemu_io`.
- **Integration role:** Regression guard against target-size corruption for tiny or unaligned sources.
- **Risks:** Uses legacy `drive-mirror` interface (vs blockdev APIs), so future refactors may need parallel coverage.
- **Study notes:** The READY-then-write path checks active updates during finalization, not just initial full copy behavior.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/152.out`
- **Purpose:** Golden unittest summary for unaligned granularity tests.
- **Important symbols/config:** `Ran 2 tests`, `OK`.
- **Integration role:** Confirms both unaligned cases pass in baseline.

