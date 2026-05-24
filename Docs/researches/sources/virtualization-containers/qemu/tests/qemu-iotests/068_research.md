# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/068

Source group: `group-036874-0a97754c841d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/061`
- **Purpose:** Exhaustive qcow2 `qemu-img amend` coverage: compat upgrade/downgrade, zero-cluster expansion, snapshots, dirty/lazy-refcount recovery, data-file behavior, invalid options, and progress reporting.
- **Important symbols/config:** `_unsupported_imgopts` constrains environment (`refcount_bits=16`, no `data_file`, default cluster/compression assumptions), many `qemu-io` pattern writes/reads, direct header dumps, snapshot/rebase/amend combinations.
- **Dependencies:** `common.rc`, `common.filter`, `qcow2.py`, `qemu-img`, `qemu-io`, Linux/file protocol.
- **Integration role:** Regression anchor for qcow2 metadata mutation semantics and safety guards around incompatible features.
- **Risks:** Very broad test; output-sensitive; can become brittle when qcow2 feature defaults/messages evolve.
- **Study notes:** Track which amend paths are intentionally rejected vs repaired (dirty refcount rebuild paths are key).

### `sources/virtualization-containers/qemu/tests/qemu-iotests/061.out`
- **Purpose evidence:** Confirms expected header transitions (v3↔v2), feature-bit clearing, repair logs, and explicit refusal cases (`data_file`, `extended_l2`, bad params).
- **Important observations:** Dirty downgrade/off-lazy paths trigger refcount rebuild; snapshot constraints block unsafe downgrade/resize; `data_file_raw` toggling has one-way restriction on existing images.
- **Integration role:** Golden output encoding intended CLI/user-facing behavior and qcow2 safety invariants.
- **Risks:** Message text and progress granularity are fragile across versions.
- **Study notes:** Error strings here define contract for many edge cases; useful for compatibility audits.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/062`
- **Purpose:** Validate that creating internal snapshots on qcow2 images with unallocated zero clusters does not leak/corrupt metadata.
- **Important symbols/config:** `compat=1.1` requirement via `_unsupported_imgopts`, `write -z`, `snapshot -c`, `_check_test_img`.
- **Dependencies:** `common.rc`, `common.filter`, qcow2 snapshot support.
- **Integration role:** Narrow regression for zero-cluster + snapshot interaction.
- **Risks:** Limited scenario depth (single layout only).
- **Study notes:** Complements larger zero-expansion matrix in 061/066.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/062.out`
- **Purpose evidence:** Snapshot after zero writes yields clean image check.
- **Integration role:** Baseline expected success path.
- **Risks:** Minimal assertions beyond “no errors found.”
- **Study notes:** Fast smoke case.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/063`
- **Purpose:** Test `qemu-img convert -n` (no-create) semantics, size constraints, round-trip integrity, and a copy-offload regression.
- **Important symbols/config:** Multiple target variants (`orig`, `raw1/raw2`, `target`), `cmp` for raw equivalence, explicit smaller-target failure path.
- **Dependencies:** `common.rc`, `common.filter`, `common.pattern`, `qemu-img`, `qemu-io`.
- **Integration role:** CLI behavior guard for non-creating conversion workflows.
- **Risks:** Depends on format-specific convert behavior; offload internals may alter failure signatures.
- **Study notes:** Regression block demonstrates ordering/data overwrite correctness under `-n`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/063.out`
- **Purpose evidence:** `-n` fails without target, succeeds with preexisting target; raw outputs identical; smaller target rejected; offload regression now passes compare.
- **Integration role:** Verifies expected exit-path behavior.
- **Risks:** No explicit stderr checks for some failures (exit-only).
- **Study notes:** “Images are identical” is key success marker.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/064`
- **Purpose:** Validate VHDX read/write interoperability against Hyper-V-created sample image patterns.
- **Important symbols/config:** `_use_sample_img iotest-dynamic-1G.vhdx.bz2`, pattern regions (`0xa5`,`0x96`,`0x00`), overwrite band `99M-157M`.
- **Dependencies:** `common.rc`, `common.filter`, sample image corpus, Linux.
- **Integration role:** Format compatibility test for VHDX data mapping and writes.
- **Risks:** Tied to sample image correctness and fixed offsets.
- **Study notes:** Includes “did not write elsewhere” checks, not just positive reads.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/064.out`
- **Purpose evidence:** Pattern reads/writes match expected region boundaries.
- **Integration role:** Captures known-good layout for that sample.
- **Risks:** Throughput/timing masked, content-only.
- **Study notes:** Useful when debugging VHDX BAT/region handling.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/065`
- **Purpose:** Python unittest suite for qcow2 “format-specific” info consistency across `qemu-img info` JSON/human and QMP `query-block`.
- **Important symbols/config:** Abstract base classes, `json_compare/human_compare`, optional zstd detection via `supports_qcow2_zstd_compression()`.
- **Dependencies:** `iotests` Python framework, `qemu_img`, `qemu_img_info`, QMP VM launch.
- **Integration role:** API contract test for metadata presentation consistency.
- **Risks:** Human-output section slicing depends on exact markers (`Format specific information`, `Child node '/file':`).
- **Study notes:** Explicitly validates runtime open options do not mutate persisted lazy-refcount metadata reporting.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/065.out`
- **Purpose evidence:** 8 unittest cases pass.
- **Integration role:** Confirms cross-interface metadata parity.
- **Risks:** No per-case output; failures require rerun for detail.
- **Study notes:** Treat as framework-level pass/fail gate.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/066`
- **Purpose:** Validate qcow2 preallocated zero cluster behavior: discard cleanup, reuse, COW boundaries, snapshot interaction, and contiguous rewrite behavior.
- **Important symbols/config:** Unaligned `IMG_SIZE`, map JSON comparison (`orig_map` vs `new_map`), blkdebug error injection for single contiguous write behavior.
- **Dependencies:** qcow2, `qemu-io`, `qemu-img map`, blkdebug driver.
- **Integration role:** Regression coverage for space reuse and metadata correctness around preallocated zeros.
- **Risks:** Map-string equality can be brittle if map formatting changes.
- **Study notes:** “Successfully reused original clusters” is main reuse invariant.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/066.out`
- **Purpose evidence:** Discard leaves no mappings; writes/readbacks correct; reuse checks succeed in all targeted scenarios.
- **Integration role:** Encodes expected reuse and snapshot semantics.
- **Risks:** Relies on textual map behavior and deterministic allocation paths.
- **Study notes:** Good reference for zero-cluster COW edge behavior.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/068`
- **Purpose:** Test saving/loading VM state into qcow2 internal snapshots, including iothread-attached device path.
- **Important symbols/config:** `_qemu` wrapper with monitor commands (`savevm`, `loadvm` twice), machine-specific `-no-shutdown` handling.
- **Dependencies:** `common.rc`, `common.filter`, runnable QEMU VM with virtio-scsi/scsi-hd.
- **Integration role:** Integration check between block layer snapshots and VMState.
- **Risks:** Timing (`sleep 1`) and machine differences can cause flakiness.
- **Study notes:** Double `loadvm` checks idempotence/basic repeatability.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/068.out`
- **Purpose evidence:** `savevm` and repeated `loadvm` succeed with and without iothread config.
- **Integration role:** Confirms monitor-level workflow still valid.
- **Risks:** Output minimal; does not validate guest functional state.
- **Study notes:** Acts as command-path smoke test.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/069`
- **Purpose:** Ensure opening an image with deleted backing file emits proper failure.
- **Important symbols/config:** Create base+overlay, delete base, attempt `qemu-io -c quit`.
- **Dependencies:** formats `qed/qcow/qcow2/vmdk`, file protocol.
- **Integration role:** Basic backing-chain failure-path validation.
- **Risks:** Error text may vary by driver.
- **Study notes:** Confirms failure on open, not deferred to read.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/069.out`
- **Purpose evidence:** Expected “Could not open backing file: No such file” message.
- **Integration role:** Golden error path.
- **Risks:** Message wording fragile.
- **Study notes:** Useful for user-facing diagnostics expectations.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/070`
- **Purpose:** Validate VHDX dirty-log handling: read-only refusal pre-replay, replay via write-open or `qemu-img check -r all`, post-replay readability.
- **Important symbols/config:** Sample dirty-log image, explicit replay instructions in expected error, second sample (`disk2vhd`) openability check.
- **Dependencies:** VHDX driver, sample images, Linux.
- **Integration role:** Journaling/recovery correctness and interoperability test.
- **Risks:** Sample-image dependency; repair counts may shift with implementation.
- **Study notes:** Distinguishes policy (RO deny) from repair mechanics.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/070.out`
- **Purpose evidence:** RO open fails until replay; replay reports 1 corruption repaired; afterwards RO read works; Disk2VHD sample opens.
- **Integration role:** Validates recovery workflow end-to-end.
- **Risks:** Output tied to check tool diagnostics.
- **Study notes:** Includes actionable remediation string shown to users.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/071`
- **Purpose:** Exercise blkdebug/blkverify via filenames, blockrefs, and dynamic QMP block graph assembly.
- **Important symbols/config:** `_require_drivers blkdebug blkverify`, QMP `blockdev-add`, injected `l2_load` / state transitions.
- **Dependencies:** file/fuse protocol, QMP, qemu-io via HMP command.
- **Integration role:** Verifies debug/verification block filters and node wiring semantics.
- **Risks:** Depends heavily on exact injected-error events and message outputs.
- **Study notes:** Also tests `set-state` behavior and error propagation on flush.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/071.out`
- **Purpose evidence:** blkverify mismatch detection, blkdebug injected I/O errors, QMP node path coverage, set-state-triggered late read failure.
- **Integration role:** Golden behavior for filter drivers in both CLI and QMP graphs.
- **Risks:** Highly text-sensitive QMP outputs.
- **Study notes:** Mismatch and injected-failure lines are key assertions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/072`
- **Purpose:** Test nested image format opening (`driver=X,file.driver=X,file.file.filename=...`) and ensure non-specified format opens only one layer.
- **Important symbols/config:** Base raw pattern write, convert to target format, nested open vs plain open negative check.
- **Dependencies:** multiple formats, file protocol.
- **Integration role:** Validates explicit layered driver graph behavior.
- **Risks:** Header-less formats may differ in negative-case expectations.
- **Study notes:** Conceptually precursor for JSON filename nesting in test 089.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/072.out`
- **Purpose evidence:** Nested open reads expected patterns; plain open fails pattern check as intended.
- **Integration role:** Confirms one-layer default probing behavior.
- **Risks:** Pattern failure string sensitivity.
- **Study notes:** Demonstrates why explicit driver stacks matter.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/073`
- **Purpose:** Validate `count_contiguous_clusters`-relevant transitions among normal/unallocated/compressed/zero clusters in qcow2 with backing file.
- **Important symbols/config:** Many two-cluster transition scenarios, compressed writes (`write -c`), zero writes (`write -z`), final `_check_test_img`.
- **Dependencies:** qcow2 with compression support, generic proto.
- **Integration role:** Regression matrix for contiguous extent accounting across cluster types.
- **Risks:** Compression behavior may vary if feature support changes.
- **Study notes:** Structured as transition pairs; good for mapping state machine expectations.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/073.out`
- **Purpose evidence:** All transition readbacks succeed, final image check clean.
- **Integration role:** Confirms mixed cluster-state transitions remain data-correct.
- **Risks:** Does not directly assert internal count values, only externally visible correctness.
- **Study notes:** Use with source to infer contiguous-count paths indirectly.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/074`
- **Purpose:** qcow2-focused `qemu-img compare` error-handling under injected read I/O errors and size mismatch.
- **Important symbols/config:** `blkdebug.conf` injects `read_aio errno=5`, helper `_compare` prints exit code.
- **Dependencies:** blkdebug support, `common.pattern`, qcow2, Linux.
- **Integration role:** Ensures compare returns expected failure code and warning behavior under faults.
- **Risks:** Exit code semantics are contract-sensitive.
- **Study notes:** Explicitly validates that I/O errors dominate compare flow.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/074.out`
- **Purpose evidence:** Injected read error reported; exit code `4`; warning on size mismatch present.
- **Integration role:** Golden for error code and warning combination.
- **Risks:** Message phrasing and code mappings could change.
- **Study notes:** `Cleanup` output is part of script trap behavior.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/075`
- **Purpose:** Cloop format input validation against malformed header fields and offset tables.
- **Important symbols/config:** Direct header pokes (`block_size`, `n_blocks`, offsets monotonicity/compressed size checks).
- **Dependencies:** sample cloop image, `poke_file`, Linux.
- **Integration role:** Parser hardening/security regression for cloop open path.
- **Risks:** Tests are strict about exact rejection conditions.
- **Study notes:** Starts with valid-first/last sector reads before corruption injections.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/075.out`
- **Purpose evidence:** Each malformed mutation yields specific refusal reason.
- **Integration role:** Documents validation error taxonomy for cloop.
- **Risks:** Error text changes can break baseline.
- **Study notes:** Monotonic offset and compressed-size checks are explicit corruption defenses.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/076`
- **Purpose:** Parallels image input validation and basic v2 write/read behavior.
- **Important symbols/config:** Header pokes for tracks/catalog/sector counts; tests valid v1 and mutable v2 paths.
- **Dependencies:** sample `parallels-v1/v2` images, `poke_file`.
- **Integration role:** Ensures robust parser bounds and v2 data path correctness.
- **Risks:** Header-format assumptions are fixed to sample layout.
- **Study notes:** Includes both pure validation failures and functional writes.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/076.out`
- **Purpose evidence:** Invalid catalog/track conditions rejected; valid v1/v2 reads/writes succeed.
- **Integration role:** Golden acceptance/rejection matrix for parallels.
- **Risks:** String matching fragility.
- **Study notes:** Confirms partial v2 block writes preserve surrounding zeros.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/077`
- **Purpose:** Stress concurrent `pread/pwrite` with read-modify-write (RMW) overlaps using blkdebug breakpoints/scheduling.
- **Important symbols/config:** Generated command streams with `break`, `wait_break`, `resume`; fixed alignment via `file.align=4k`; extensive post-write pattern verification.
- **Dependencies:** raw format, blkdebug-enabled qemu-io semantics.
- **Integration role:** Concurrency/race regression for block layer request serialization/dependencies.
- **Risks:** Timing-dependent (`sleep 100`) and sensitive to scheduler/implementation changes.
- **Study notes:** Verification phase is the real assertion; masked write logs reduce nondeterminism.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/077.out`
- **Purpose evidence:** Many concurrent writes complete; detailed readback pattern checks pass; final image check clean.
- **Integration role:** Confirms no lost/overwritten data across stressed RMW interleavings.
- **Risks:** Output intentionally normalized; may hide nuanced timing regressions.
- **Study notes:** Focus on final reads and `_check_test_img` result.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/078`
- **Purpose:** Bochs format parser validation for catalog size, extent size, and disk-size/catalog consistency.
- **Important symbols/config:** Header offset mutations (`catalog_size`, `extent_size`, `disk_size`) using `poke_file`.
- **Dependencies:** sample bochs image.
- **Integration role:** Protects against overflow/invalid geometry acceptance.
- **Risks:** Relies on static header offsets.
- **Study notes:** Includes two independent “catalog too small” constructions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/078.out`
- **Purpose evidence:** Invalid conditions are rejected with targeted diagnostics.
- **Integration role:** Baseline for bochs validation error handling.
- **Risks:** Error wording dependency.
- **Study notes:** Valid baseline read confirms sample integrity first.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/079`
- **Purpose:** Check qcow2 `preallocation=metadata` across multiple cluster sizes, including invalid upper bound.
- **Important symbols/config:** loop over cluster sizes up to 4 MiB, `_require_large_file 4G`.
- **Dependencies:** qcow2 create path, large-file-capable environment.
- **Integration role:** Option-boundary regression for image creation parameters.
- **Risks:** Environment-dependent skip/failure on constrained systems.
- **Study notes:** Only creation path tested; no post-create I/O validation.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/079.out`
- **Purpose evidence:** Accepts sizes up to 2 MiB clusters; rejects 4 MiB with explicit bounds error.
- **Integration role:** Encodes cluster-size constraint contract.
- **Risks:** Bound values may change with future format extensions.
- **Study notes:** Demonstrates that formatting line omits explicit cluster size in normalized output.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/080`
- **Purpose:** Broad qcow2 on-disk metadata validation by corrupting header/table/snapshot/L1/L2 fields and testing open/snapshot/convert/amend robustness.
- **Important symbols/config:** Many explicit byte offsets into qcow2 header/snapshot structures; manipulates snapshot entry fields (`l1_offset`, `l1_size`); checks behavior under `overlap-check.inactive-l2=on`.
- **Dependencies:** qcow2 internals, `poke_file`, qemu-img/qemu-io.
- **Integration role:** Security and corruption-hardening regression suite.
- **Risks:** Very sensitive to qcow2 structure/version evolution and error text.
- **Study notes:** Includes both fail-fast validations and “image may be partially corrupted” aftermath checks via `_check_test_img`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/080.out`
- **Purpose evidence:** Corruptions trigger targeted validation errors; some operations report leaks/corruption after forced bad snapshot entries.
- **Integration role:** Documents expected failure surfaces and damage reporting.
- **Risks:** Output is long and detail-sensitive.
- **Study notes:** Snapshot L1 offset/size corruption sections are key for understanding inactive snapshot safety checks.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/081`
- **Purpose:** Functional and management-plane testing of quorum driver: voting, mismatch reporting, rewrite-corrupted, blkverify mode, and dynamic child graph changes.
- **Important symbols/config:** 3-child quorum (`vote-threshold=2`), QMP events (`QUORUM_REPORT_BAD`), read-only parent with rewrite enabled, `x-blockdev-change` add/remove child.
- **Dependencies:** quorum driver, virtio-scsi device, QMP, raw files.
- **Integration role:** Comprehensive regression for replicated-storage semantics and runtime reconfiguration rules.
- **Risks:** Event timing/rate limiting and exact QMP error text can vary.
- **Study notes:** Distinguishes normal quorum mode from strict 2-child `blkverify=on` constraints.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/081.out`
- **Purpose evidence:** Majority reads succeed, corruption detected/reported, rewrite repairs child, broken quorum yields I/O error, blkverify constraints enforced, dynamic add/remove rules validated.
- **Integration role:** Golden behavior across quorum operational modes.
- **Risks:** Depends on generated-node-id filtering and event ordering.
- **Study notes:** `QUORUM_REPORT_BAD` presence is central for monitoring semantics.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/082`
- **Purpose:** Validate `qemu-img` CLI parsing/merging precedence for `create/convert/amend`, `-o help/?` behavior, malformed option lists, and incompatible option combinations (e.g., `-C` with `-S/-c/--salvage`).
- **Important symbols/config:** helper `run_qemu_img`, repeated `-f/-O/-o` scenarios, backing-file comma-escape edge cases, bochs negative cases.
- **Dependencies:** `qemu-img`, bochs driver presence, qcow2 format options.
- **Integration role:** Contract test for user-facing CLI parser and option semantics.
- **Risks:** Extremely output-text dependent; help listings evolve over time.
- **Study notes:** Strong reference for “last option wins” and merged `-o` key rules.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/082.out`
- **Purpose evidence:** Confirms precedence/merge behavior, help output variants, invalid option list detection, incompatible option errors, amend-specific help set, and unsupported-format messages.
- **Integration role:** Golden parser behavior matrix.
- **Risks:** Long help text is brittle across option additions/removals.
- **Study notes:** Useful for downstream tooling that shells out to `qemu-img`.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/083`
- **Purpose:** NBD client robustness against unexpected server disconnects during negotiation/request/reply/data across TCP and Unix sockets, plus classic negotiation mode.
- **Important symbols/config:** `check_disconnect` generates fault-injector config (`event`,`when`), launches `nbd-fault-injector.py`, builds `nbd+tcp`/`nbd+unix` URLs.
- **Dependencies:** raw over nbd protocol, Python fault injector, socket handling.
- **Integration role:** Network/protocol resilience regression for block client error handling.
- **Risks:** Asynchronous server startup/parsing loop and timing can be flaky.
- **Study notes:** Enumerates short-reply byte-count injections for handshake stages.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/083.out`
- **Purpose evidence:** Most early disconnects fail open; later-stage disconnects become read I/O errors; “after data” may still complete read.
- **Integration role:** Expected error-shape map by protocol phase.
- **Risks:** Port/socket text normalized; subtle behavior differences can appear across NBD implementations.
- **Study notes:** Compare tcp/unix parity to detect transport-specific regressions.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/084`
- **Purpose:** VDI header-boundary validation and static-vs-dynamic creation smoke checks.
- **Important symbols/config:** Header field pokes for disk size, block size, blocks-in-image; max size boundary near `512TB - 128MB`.
- **Dependencies:** VDI driver, `poke_file`, `stat`.
- **Integration role:** Guards VDI parser limits and supported geometry constraints.
- **Risks:** Assumes fixed header offsets/layout.
- **Study notes:** Explicitly asserts only 1 MiB block size support.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/084.out`
- **Purpose evidence:** Static file size differs as expected; max-size accepted at boundary, rejected above; invalid bitmap/blocks and non-1MiB block sizes rejected.
- **Integration role:** Baseline for VDI limit enforcement.
- **Risks:** Numerical diagnostics may change formatting.
- **Study notes:** Contains concrete max-supported constants useful for docs.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/085`
- **Purpose:** Live snapshot QMP integration tests for `blockdev-snapshot-sync`, transactional snapshots, and `blockdev-snapshot` graph constraints/errors.
- **Important symbols/config:** helper functions for QMP command construction, iterative snapshot chains, `blockdev-add` overlays with/without backing, loop/cycle negative tests.
- **Dependencies:** `common.qemu` harness, qcow2, QMP transaction support.
- **Integration role:** Validates runtime snapshot API behavior and block graph safety checks.
- **Risks:** Large stateful test; failures can cascade due to shared QEMU session state.
- **Study notes:** Clearly separates valid operations from intentional invalid graph manipulations.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/085.out`
- **Purpose evidence:** Valid snapshots create chained overlays; invalid calls return expected GenericError reasons (missing params, overlay in use, backing present, cycle creation, nonexistent nodes).
- **Integration role:** Golden QMP-level behavior for live snapshot commands.
- **Risks:** Error descriptions may drift.
- **Study notes:** Transactional snapshots demonstrate dual-disk chain progression.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/086`
- **Purpose:** Verify progress output (`-p`) from `qemu-img convert`.
- **Important symbols/config:** Sparse writes at selected offsets then convert with `-p`; carriage returns normalized to newlines.
- **Dependencies:** `qemu-img`, qcow2/raw formats.
- **Integration role:** CLI UX/progress-reporting regression.
- **Risks:** Progress step granularity can vary by implementation.
- **Study notes:** Designed to produce multiple progress increments from sparse extents.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/086.out`
- **Purpose evidence:** Progress percentages emitted from `0` to `100` with final duplicate `100`.
- **Integration role:** Baseline progress formatting behavior.
- **Risks:** Output cadence can change with copy algorithm changes.
- **Study notes:** Duplicate terminal `100%` is expected in this baseline.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/087`
- **Purpose:** Negative and compatibility tests for `blockdev-add` QMP argument validation, node-name collisions, AIO constraints, and encryption handling.
- **Important symbols/config:** duplicate `id/node-name` checks, `aio=native` without `cache.direct`, qcow AES vs LUKS open behavior, missing driver error.
- **Dependencies:** QMP, working LUKS support, qcow2.
- **Integration role:** Ensures robust QMP parameter validation and secure encryption policy.
- **Risks:** Encryption policy messages can change with deprecation/security updates.
- **Study notes:** Shows AES-CBC qcow accepted by tooling but rejected in system emulator open path.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/087.out`
- **Purpose evidence:** Missing node-name/driver and duplicates rejected; native AIO constraint enforced; AES-CBC rejected; LUKS accepted.
- **Integration role:** Golden failures/successes for blockdev-add API constraints.
- **Risks:** Exact GenericError wording.
- **Study notes:** Good quick reference for current encryption support policy.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/088`
- **Purpose:** Validate VPC/VHD block size field rejection on invalid values.
- **Important symbols/config:** Poke dynamic-header block size at `512+32`, test read and write opens.
- **Dependencies:** vpc format driver, `poke_file`.
- **Integration role:** Parser hardening for VPC geometry sanity.
- **Risks:** Narrow scope (single field only).
- **Study notes:** Tests both read and write paths for same invalid header.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/088.out`
- **Purpose evidence:** Invalid block sizes `0`, `128`, `0x12345678` all reject on open for read/write.
- **Integration role:** Baseline VPC header validation outputs.
- **Risks:** Message text drift.
- **Study notes:** Confirms early open-time validation.

### `sources/virtualization-containers/qemu/tests/qemu-iotests/089`
- **Purpose:** Test JSON filename support: nested format graphs, explicit `backing:null`, blkdebug JSON object equivalence, `qemu-img info` with JSON, and option-merging precedence.
- **Important symbols/config:** Guard against quote in `$TEST_IMG`; JSON strings passed to qemu-io/qemu-img; compares explicit nested driver graph vs default probing behavior.
- **Dependencies:** qcow2, file/fuse, blkdebug, JSON filename parser.
- **Integration role:** Regression for modern block graph specification via JSON in CLI paths.
- **Risks:** Highly sensitive to quoting/escaping and parser semantics.
- **Study notes:** Reuses concepts from tests 071/072; especially useful for understanding merge precedence between direct options and JSON-embedded options.

