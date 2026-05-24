# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/213

Source group: `group-036880-f759428f91e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/213`
- **Purpose:** Validates `blockdev-create` for `vhdx` over `file`: defaults, explicit defaults, non-default options, and invalid parameter handling.
- **Important symbols/config:** `log-size`, `block-size`, `subformat` (`dynamic`/`fixed`), `block-state-zero`, size boundary values (`0`, `64 TiB`, invalid > `64 TiB`), invalid `BlockdevRef`.
- **Dependencies:** Python `iotests` harness (`VM`, `blockdev_create`, `img_info_log`), QMP `blockdev-add/create`.
- **Integration role:** Regression contract for VHDX option validation and error strings from block layer job execution.
- **Risks:** Tight coupling to exact validation behavior/messages; TODO notes missing negative-size coverage (QAPI limitation).
- **Study notes:** Good reference for VHDX legal range semantics: block size must be 1MB-multiple power-of-two and <=256MB; log size must be 1MB-multiple and <4GB.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/213.out`
- **Purpose evidence:** Confirms success paths and expected failures for all tested VHDX creation cases.
- **Key observed contracts:** max size `64TB`; explicit errors for bad `block-size`/`log-size`; invalid node reference emits lookup failure.
- **Integration signal:** Demonstrates async job lifecycle (`blockdev-create` + `job-dismiss`) used by harness.
- **Risk:** Output is message-sensitive; wording changes in validation can break golden file.
- **Study note:** `cluster_size` in `qemu-img info` tracks chosen VHDX block size.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/214`
- **Purpose:** Tests qcow2 compressed cluster robustness: corrupted compressed-descriptor sizes, repair behavior, and multi-cluster compression writes.
- **Important symbols/config:** `cluster_size=2M`/`64K`, `compression_type=zlib`, `poke_file` at L2 entries (`0x800000`, `0x800008`), `_check_test_img -r all`.
- **Dependencies:** `common.rc/filter`, `qemu-io`, `qemu-img`, low-level file byte patching.
- **Integration role:** Protects qcow2 decompression, refcount accounting, and repair-path behavior under malformed metadata.
- **Risks:** Depends on specific internal offsets/descriptor layout; brittle if qcow2 internals evolve.
- **Study notes:** Highlights known checker gap: corrupted compressed size may evade plain `qemu-img check` until refcount inconsistencies surface.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/214.out`
- **Purpose evidence:** Shows read failures for undersized descriptors, successful reads with oversized descriptors after file growth, then refcount repairs.
- **Key observed contracts:** `qemu-img check -r all` repairs leaked/refcount issues; reports `compressed-clusters`.
- **Integration signal:** Verifies compressed write path through `compress` driver wrappers.
- **Risk:** Performance/stat lines are filtered, but corruption count/wording is still strict.
- **Study note:** Repair adjusts refcounts, not compressed-size metadata (explicit TODO in test).

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/215`
- **Purpose:** Validates copy-on-read (COR filter) into qcow2 wrapper image, including large aligned reads and read-only incompatibility.
- **Important symbols/config:** `copy-on-read` filter driver, blkdebug injection on `cor_write`, 2GiB-scale reads, rebase-and-compare final check.
- **Dependencies:** `common.rc/filter`, `qemu-io`, `qemu-img`, optional memory pressure handling.
- **Integration role:** Guards COR correctness (data copy + explicit-zero semantics) and command behavior under mixed allocated/unallocated regions.
- **Risks:** Large-memory read can skip test (`_notrun`) on constrained hosts; geometry quirks handled for `vpc`.
- **Study notes:** Good example of validating data equivalence after breaking backing chain.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/215.out`
- **Purpose evidence:** COR reads succeed; read-only COR open fails; map output confirms copied allocation regions.
- **Key observed contracts:** `Block node is read-only` for COR on `-r`; image compare identical after rebase.
- **Integration signal:** Confirms no unintended overwrite of preallocated cluster when adjacent cluster copied.
- **Risk:** Mapping granularity/extent prints can vary with backend changes.
- **Study note:** Output proves explicit zero cluster preservation across COR.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/216`
- **Purpose:** Tests COR filter-node permission model across nested filter/raw nodes and backing chain.
- **Important symbols/config:** Deep `blockdev-add` graph with multiple `copy-on-read`/`raw` layers; HMP `qemu-io node0 "read 0 64M"` trigger.
- **Dependencies:** Python `iotests`, Linux backing-format support.
- **Integration role:** Regression for historical permission/assertion issues of legacy COR path through filters.
- **Risks:** Minimal assertions rely on follow-up data checks; could miss subtle permission changes not surfacing as hard error.
- **Study notes:** Explicit comments explain why filter-node COR is safer than legacy `copy-on-read=on` drive option.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/216.out`
- **Purpose evidence:** `blockdev-add` succeeds; COR trigger returns empty monitor output; post-check stage passes.
- **Integration signal:** No error implies permission negotiation worked across layered nodes.
- **Risk:** Sparse output provides low diagnostic depth on partial regressions.
- **Study note:** This is a “no-crash/no-assert + data correctness” style regression.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/217`
- **Purpose:** Simulates I/O error during qcow2 internal snapshot deletion and validates leak detection/repair.
- **Important symbols/config:** blkdebug inject on `cluster_free` (`errno=5`), snapshot create/delete, `_check_test_img -r leaks`.
- **Dependencies:** qcow2-only behavior, `qemu-img snapshot/check`, `common.rc/filter`.
- **Integration role:** Ensures snapshot deletion failure leaves recoverable state and leak-only corruption class.
- **Risks:** Strong dependence on qcow2 refcount behavior and repair messaging.
- **Study notes:** Documents expected post-failure state: leaks + OFLAG_COPIED inconsistencies repairable by checker.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/217.out`
- **Purpose evidence:** Snapshot deletion fails on injected I/O error; snapshot removed but clusters leaked.
- **Key observed contracts:** Leak report then successful `-r leaks` repair with follow-up clean check.
- **Integration signal:** Confirms checker can reconstruct consistent refcounts after interrupted cleanup.
- **Risk:** Exact leak cluster IDs may shift with metadata layout changes.
- **Study note:** Useful for understanding qcow2 snapshot delete failure mode semantics.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/218`
- **Purpose:** Verifies mirror job cancel event semantics pre/post convergence and quit-path with throttled source node.
- **Important symbols/config:** `block-job-cancel force={true,false}`, READY state, `throttle-group`, `null-co` target.
- **Dependencies:** Python `iotests`, QMP job/event waiting.
- **Integration role:** Encodes event contract: pre-ready cancel => CANCELLED; ready cancel force=false => COMPLETED; force=true => CANCELLED.
- **Risks:** Event ordering timing sensitivity; mitigated by explicit waits.
- **Study notes:** Clarifies semantic difference between “cancel as finalize” vs forced abort for mirror jobs.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/218.out`
- **Purpose evidence:** Matches expected `BLOCK_JOB_READY/COMPLETED/CANCELLED` permutations.
- **Key observed contracts:** Quit from throttled mirror path returns cleanly.
- **Integration signal:** Ensures management layers can depend on event type for state handling.
- **Risk:** Flaky if rate-limit behavior changes significantly.
- **Study note:** Good canonical output for mirror cancellation semantics.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/219`
- **Purpose:** Comprehensive lifecycle/state-machine test for block jobs under both legacy `block-job-*` and modern `job-*` QMP verbs.
- **Important symbols/config:** Helpers `pause_wait`, `test_pause_resume`, `test_job_lifecycle`; states `created/running/ready/standby/waiting/pending/concluded/null`; `auto-finalize`, `auto-dismiss`.
- **Dependencies:** qcow2, `drive-mirror` and `drive-backup`, deterministic throttling (`speed`, `buf_size`, `x-perf.max-chunk`).
- **Integration role:** Contract test for command legality by state and cross-compat of old/new job commands.
- **Risks:** High complexity and timing loops (`while` polling), could hide race/fairness issues on slow hosts.
- **Study notes:** Strong reference for expected state transitions and verb rejection errors.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/219.out`
- **Purpose evidence:** Exhaustive event and error traces confirm allowed/forbidden commands per state.
- **Key observed contracts:** Mixed pause/resume command families interoperate; invalid verbs return `GenericError` with state-specific message.
- **Integration signal:** Validates `auto-finalize/auto-dismiss` permutations on backup jobs.
- **Risk:** Golden output long and brittle to state-label or message wording changes.
- **Study note:** Shows backup jobs can pass through transient pause/running before waiting/pending.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/220`
- **Purpose:** Stress boundary where qcow2 compressed cluster placement exceeds representable offsets in huge sparse images.
- **Important symbols/config:** 513T image, `cluster_size=2M`, `refcount_bits=1`; manual refcount table population via `poke_file`; attempted compressed write then normal write.
- **Dependencies:** Linux filesystem supporting huge sparse files (`_require_large_file`), raw writes to metadata.
- **Integration role:** Guards overflow/limit handling in compression path without corrupting image for subsequent non-compressed writes.
- **Risks:** Environment-dependent (filesystem capabilities), synthetic metadata surgery is fragile.
- **Study notes:** Documents checker limitation re leaked clusters beyond EOF before later allocations.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/220.out`
- **Purpose evidence:** Compressed write fails with `File too large`; normal write still succeeds; final check reports expected leaks.
- **Key observed contracts:** Failed compressed write can still allocate metadata (file size jump), but remains recoverable.
- **Integration signal:** Verifies boundary handling at compressed address-encoding limits.
- **Risk:** Leak counts/size values tied to crafted layout.
- **Study note:** Useful to understand interaction of compression limits and refcount expansion.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/221`
- **Purpose:** Tests `qemu-img map` behavior on unaligned raw file sizes and post-write tail rounding.
- **Important symbols/config:** size `65537`, `truncate`, `discard`, single-byte write at offset `65536`.
- **Dependencies:** Linux raw/file behavior, `qemu-io`, `qemu-img`.
- **Integration role:** Ensures block map reports consistent data/zero regions around sub-sector tails.
- **Risks:** Host FS block/page behavior variability mitigated by pre-discard.
- **Study notes:** Demonstrates map can expose padded tail (`511` bytes) after 1-byte write at boundary.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/221.out`
- **Purpose evidence:** Map outputs expected split: zero region, one-byte data extent, trailing zero tail.
- **Key observed contracts:** After truncate/reopen, map remains stable.
- **Integration signal:** Confirms handling of unaligned EOF for raw driver.
- **Risk:** `OFFSET` filtering masks physical offsets but logical segmentation still strict.
- **Study note:** Good baseline for unaligned raw map semantics.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/223`
- **Purpose:** End-to-end dirty bitmap export over NBD, including QMP export APIs, error handling, iothread path, and qemu-nbd server parity.
- **Important symbols/config:** Persistent bitmaps `b` (64K) and `b2` (512), disabled/enabled states, `nbd-server-*`, `block-export-add`, `x-dirty-bitmap` maps.
- **Dependencies:** `common.qemu`, `common.nbd`, qcow2 compat 1.1, Linux.
- **Integration role:** Validates metadata contexts exposure, read-only/writable constraints with bitmaps, and management API errors.
- **Risks:** Highly integration-heavy; many expected error strings/events can be brittle.
- **Study notes:** Excellent reference for bitmap granularity effect on NBD block-status map.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/223.out`
- **Purpose evidence:** Shows successful/failed export operations, listed meta contexts, and bitmap-based map differences (`b` vs `b2` vs cross-node `b3`).
- **Key observed contracts:** Enabled bitmap requires writable export; missing bitmap rejected; duplicate export IDs rejected.
- **Integration signal:** Confirms behavior is identical under normal and iothread attachment.
- **Risk:** Large golden output sensitive to command ordering and event timing.
- **Study note:** Demonstrates `BLOCK_EXPORT_DELETED` events on remove/stop lifecycle.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/224`
- **Purpose:** Checks `json:{}` filename handling in `block-commit` internal BDS path, with/without `filter_node_name`.
- **Important symbols/config:** manually constructed backing chain ending in `null-co`; `node_info(...)[image][filename]` JSON parsing; `filter_node_name` toggle.
- **Dependencies:** Python `iotests`, backing formats with node graph control.
- **Integration role:** Ensures internal commit filter (`commit_top`) appears only when requested and filename serialization remains valid JSON.
- **Risks:** Relies on internal filename representation details and transient commit filter topology.
- **Study notes:** Useful for understanding when top node filename stays plain vs JSON-encoded graph.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/224.out`
- **Purpose evidence:** Captures `block-commit` arguments using JSON filenames for `top`/`base`; includes `filter-node-name` variant.
- **Key observed contracts:** Both variants accepted; no errors before pause.
- **Integration signal:** Confirms command-path accepts JSON filenames from `node_info`.
- **Risk:** JSON field ordering/escaping changes could affect exact output.
- **Study note:** Shows practical shape of serialized nested backing descriptors.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/225`
- **Purpose:** Tests VMDK backing correlation enforcement against matching base, wrong base, and non-VMDK backing node.
- **Important symbols/config:** `-blockdev` explicit `backing` node wiring, `make_opts`, monitor `qemu-io overlay "read 0 512"`.
- **Dependencies:** vmdk-only, Linux, monitor-based QEMU control.
- **Integration role:** Protects VMDK parent-CID/backing consistency checks in read path.
- **Risks:** Uses low-level override behavior noted as FIXME in comments.
- **Study notes:** Demonstrates graceful failure (`Invalid argument`) instead of crash for mismatched backing.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/225.out`
- **Purpose evidence:** Matching backing read succeeds; mismatched/non-vmdk backing read fails.
- **Key observed contracts:** Failure mode is clean runtime read error, not startup crash.
- **Integration signal:** Confirms correlation check is enforced at access time.
- **Risk:** Error text may vary by backend.
- **Study note:** Good sanity output for VMDK backing validation.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/226`
- **Purpose:** Verifies file-type validation for protocol drivers `file`, `host_device`, `host_cdrom` under RO/RW opens.
- **Important symbols/config:** Directory used as invalid target, `/dev/null` checks, `locking=off`.
- **Dependencies:** Linux file type semantics; `qemu-io` open option parsing.
- **Integration role:** Tests protocol-level precondition checks and differing RO/RW error paths.
- **Risks:** Device file behavior may differ on non-Linux; test already Linux-gated.
- **Study notes:** Captures stricter “regular file required” vs “char/block device required” distinctions.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/226.out`
- **Purpose evidence:** Correct driver-specific type errors for directory and `/dev/null` cases.
- **Key observed contracts:** RO path emits explicit driver requirement message; RW may fail earlier with open(2) directory error.
- **Integration signal:** Confirms protocol drivers do not silently accept wrong file kinds.
- **Risk:** Minor wording drift can break golden file.
- **Study note:** Illustrates asymmetry between RO validation and RW open failures.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/227`
- **Purpose:** Compares `query-blockstats` results across `-drive`/`-blockdev` setups and attached/unattached block backends.
- **Important symbols/config:** Four launch patterns (`if=virtio`, `if=none`, plain `-blockdev`, `-blockdev + -device`).
- **Dependencies:** `virtio-blk` device availability, QMP pretty output filters.
- **Integration role:** Ensures observability contracts (which BBs appear, `device` naming, `qdev` presence).
- **Risks:** Node/device naming conventions may evolve.
- **Study notes:** Shows unattached `-blockdev` node yields empty `query-blockstats` list.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/227.out`
- **Purpose evidence:** Outputs stats entries for attached devices; none for standalone node.
- **Key observed contracts:** `device` field differs (`virtio0`, `none0`, empty string with explicit `-device` path).
- **Integration signal:** Validates account flags default (`account_invalid`, `account_failed`) in idle state.
- **Risk:** Field set/order may grow over time.
- **Study note:** Good sample schema for blockstats consumers.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/228`
- **Purpose:** Defines when backing file is treated as overridden, affecting top node `bs->filename` plain vs `json:{}`.
- **Important symbols/config:** `change-backing-file`, explicit `backing` overrides (`null`, `None`), `blockdev-snapshot` reattachment.
- **Dependencies:** Linux, backing-file-capable formats (`qcow2`, `qed`), node introspection.
- **Integration role:** Regression around canonicalization/identity of backing references and runtime graph overrides.
- **Risks:** Behavior intentionally nuanced; some cases marked potential future-fix (`file:` prefix mismatch).
- **Study notes:** Distinguishes header `full-backing-filename` from actual backing BDS relationship.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/228.out`
- **Purpose evidence:** Shows transitions between plain filename and JSON filename under different override scenarios.
- **Key observed contracts:** Setting header to `null-co://` or non-canonical variant triggers JSON filename; reopening can re-resolve.
- **Integration signal:** Confirms restoring original backing node recovers plain representation.
- **Risk:** Serialization shape can change while semantics stay same.
- **Study note:** Useful trace for debugging “why did QEMU emit json filename?” questions.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/229`
- **Purpose:** Regression test for force-canceling a block job paused by I/O error.
- **Important symbols/config:** `drive-mirror` with blkdebug one-shot write error; `on-*-error=stop`; `block-job-cancel force=true`.
- **Dependencies:** `common.qemu`, Linux, backing-format support (`qcow2`,`qed`).
- **Integration role:** Ensures force-cancel path can transition paused-error job to cancelled without assertion/crash.
- **Risks:** Event race with optional repeated `BLOCK_JOB_ERROR` handled by filtering.
- **Study notes:** Documents expected transient state: paused -> running -> aborting -> cancelled.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/229.out`
- **Purpose evidence:** Captures injected error pause then successful forced cancellation.
- **Key observed contracts:** `BLOCK_JOB_CANCELLED` emitted; no assertion signature.
- **Integration signal:** Confirms management action reliability on errored jobs.
- **Risk:** Offset value filtered due nondeterministic progress.
- **Study note:** Event sequence is the core regression oracle.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/231`
- **Purpose:** Validates RBD/Ceph legacy-vs-modern option parsing without requiring live Ceph.
- **Important symbols/config:** filename-encoded options vs `json:{file.pool,file.image,file.conf}`; escaped slash regression case.
- **Dependencies:** `rbd` protocol support in build; `qemu-img`.
- **Integration role:** Parser regression guard: expected connection failure, but after successful parse (no crash/segfault).
- **Risks:** Depends on downstream Ceph error text pattern.
- **Study notes:** Captures deprecation warning for legacy keyvalue-in-filename syntax.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/231.out`
- **Purpose evidence:** Both syntaxes reach expected monitor-discovery failure; escaped-name create does not crash parser.
- **Key observed contracts:** Deprecation warning for legacy syntax; failure reason “error connecting”.
- **Integration signal:** Confirms robust handling of escaped `/` in image name.
- **Risk:** Ceph library messages may vary by version.
- **Study note:** “Fail in right way” rather than success test.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/232`
- **Purpose:** Tests `auto-read-only` interactions with `read-only` across `-drive` and `-blockdev` for writable and chmod-readonly files.
- **Important symbols/config:** exhaustive option matrix; `info block -n`; explicit root-user guard.
- **Dependencies:** Linux file permissions, monitor/HMP output filtering.
- **Integration role:** Defines compatibility behavior and startup failure conditions under permission mismatch.
- **Risks:** Requires non-root semantics; environmental privilege can invalidate test.
- **Study notes:** Shows defaults differ depending on frontend (`-drive` often auto-upgrades to RO).

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/232.out`
- **Purpose evidence:** Matrix output confirms when open succeeds RO fallback vs permission-denied hard failure.
- **Key observed contracts:** `auto-read-only=on` permits opening RO files as writable request fallback; explicit off can fail.
- **Integration signal:** Behavior differs slightly between `-drive` and `-blockdev` defaults.
- **Risk:** CLI error formatting sensitive.
- **Study note:** Handy decision table for frontend option semantics.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/233`
- **Purpose:** End-to-end NBD TLS integration coverage: x509, PSK, hostname verification, authz, TCP/UNIX transport, and I/O.
- **Important symbols/config:** generated CAs/clients, `tls-creds-*` objects, `tls-hostname`, `tls-authz`, `authz-simple`, server log review.
- **Dependencies:** `common.tls`, `common.nbd`, `QEMU_NBD`, OpenSSL/GnuTLS stack behaviors.
- **Integration role:** Security regression suite for handshake policy enforcement and interoperability across qemu-img/qemu-io/qemu-nbd.
- **Risks:** Crypto/library message wording and DN formatting can vary.
- **Study notes:** Demonstrates required hostname override for UNIX sockets and mismatch-CA failure mode.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/233.out`
- **Purpose evidence:** Shows expected pass/fail for every TLS mode combination and authorization checks.
- **Key observed contracts:** starttls denial against plain server; TLS-required denial against plain client; cert hostname/issuer failures; PSK mismatch failure.
- **Integration signal:** Successful authenticated I/O proves functional data path under TLS.
- **Risk:** Server log text is implementation-specific and brittle.
- **Study note:** Final log confirms authz denies specific distinguished names.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/234`
- **Purpose:** Verifies migration with block graphs assembled from separate nodes, including activation/inactivation and multi-parent edge case.
- **Important symbols/config:** two VMs, FIFOs for `exec:` migration, explicit file/qcow2/backing nodes, post-migration reconfiguration adding second parent.
- **Dependencies:** qcow2, Linux FIFOs, migration event support.
- **Integration role:** Guards migration correctness when node creation order differs and graph has additional parent references.
- **Risks:** Timing-sensitive migration waits; short timeout may be flaky under load.
- **Study notes:** Tests both A→B and B→A with graph mutation between rounds.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/234.out`
- **Purpose evidence:** Both migration directions complete with expected statuses (`completed`, `postmigrate`/`running` roles swapped).
- **Key observed contracts:** MIGRATION events include `setup`, `active`, `device`, `completed`.
- **Integration signal:** Second-parent configuration does not block reverse migration.
- **Risk:** Event duplication/order nuances can vary.
- **Study note:** Confirms destination reports `active/completed` without `setup` phase.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/235`
- **Purpose:** Regression for mirror deadlock involving qcow2 + large image + throttle/iothread conditions.
- **Important symbols/config:** 1GiB preallocated qcow2, direct `QEMUMachine` usage with KVM+TCG fallback, throttle group targeting `null-co`.
- **Dependencies:** Python `qemu.machine`, accelerator availability.
- **Integration role:** “No hang” test by waiting for `BLOCK_JOB_READY` within timeout.
- **Risks:** Environment-specific acceleration differences can affect reproducibility.
- **Study notes:** Comments capture conditions previously needed to reproduce deadlock.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/235.out`
- **Purpose evidence:** Only empty successful QMP returns; absence of timeout/hang is pass criterion.
- **Integration signal:** Mirror reaches ready and VM shuts down cleanly.
- **Risk:** Minimal output gives little diagnostics on partial slowdown issues.
- **Study note:** This is primarily a liveness regression sentinel.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/236`
- **Purpose:** Tests dirty bitmap transaction semantics and merge correctness.
- **Important symbols/config:** bitmaps A/B/C/D; transaction with `abort`; merge `B+C -> D`; checksum compare via `x-debug-block-dirty-bitmap-sha256`.
- **Dependencies:** QMP bitmap actions, `query-block`, HMP writes.
- **Integration role:** Validates atomic rollback on aborted transaction, recording toggles, and deterministic merge results.
- **Risks:** Uses debug command (`x-debug-*`), may be less stable across interfaces.
- **Study notes:** Good model for safe merge workflow: create disabled target then merge.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/236.out`
- **Purpose evidence:** Aborted transactions leave state unchanged; successful merge creates `bitmapD` matching `bitmapA` count/checksum expectations.
- **Key observed contracts:** `recording` false after disable; counts reflect cluster-level granularity math.
- **Integration signal:** Remove operations cleanly empty bitmap list.
- **Risk:** Bitmap order in query output may vary.
- **Study note:** Output is a practical tutorial of bitmap lifecycle operations.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/237`
- **Purpose:** Comprehensive `vmdk` `blockdev-create` coverage over defaults, adapter types, extent/subformat rules, and split extent sizing.
- **Important symbols/config:** `adapter-type` enum, `subformat` variants (`monolithic*`, `twoGbMaxExtent*`), explicit `extents` list sizing via `ceil(size/2^31)`.
- **Dependencies:** Python `iotests`, `math`, pre-created extent files.
- **Integration role:** Contracts for VMDK creation option validation and descriptor/extents generation.
- **Risks:** Strong dependence on exact validation errors and extent accounting behavior.
- **Study notes:** Useful for mapping virtual size to number of extents in 2GB-max subformats.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/237.out`
- **Purpose evidence:** Success/failure outputs align with adapter enum checks and extent requirements.
- **Key observed contracts:** Missing extent/extra extent errors; invalid adapter types rejected with type/value-specific errors.
- **Integration signal:** `qemu-img info` confirms created type and per-extent virtual sizes.
- **Risk:** CID/randomized fields are filtered but structural info remains strict.
- **Study note:** Confirms split 5GiB image into 2G + 2G + 1G extents.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/238`
- **Purpose:** Regression for segfault on throttle-group member unregister with iothread-attached SCSI device removal.
- **Important symbols/config:** `block_set_io_throttle` on `scsi-hd` under `virtio-scsi` with iothread, then `device_del`.
- **Dependencies:** generic iotests VM with device model support.
- **Integration role:** Ensures teardown path of throttled block backend is crash-safe.
- **Risks:** No deep assertions beyond successful command returns.
- **Study notes:** Minimal reproducer for unregister path stability.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/238.out`
- **Purpose evidence:** All QMP commands return `{}`; no crash.
- **Integration signal:** Device delete after throttling succeeds.
- **Risk:** Silent pass may miss subtle resource leaks.
- **Study note:** Pure crash-regression output.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/239`
- **Purpose:** Sanity test that DMG sample converts to raw successfully.
- **Important symbols/config:** `_use_sample_img simple-dmg.dmg.bz2`, `qemu-img convert`.
- **Dependencies:** DMG format support and test sample asset.
- **Integration role:** Basic compatibility gate for DMG reader path.
- **Risks:** Very narrow coverage (conversion success only).
- **Study notes:** No data integrity verification beyond command exit code.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/239.out`
- **Purpose evidence:** Test reaches `*** done` with no conversion errors.
- **Integration signal:** Minimal success criterion satisfied.
- **Risk:** Lacks semantic verification of converted content.
- **Study note:** Best treated as smoke test.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/240`
- **Purpose:** Unittest-style hotplug/unplug scenarios with iothreads and shared block nodes, including NBD export coexistence.
- **Important symbols/config:** Four `QMPTestCase` methods; `null-co` node shared across SCSI disks and NBD server.
- **Dependencies:** Python unittest via `iotests.main()`, virtio-scsi support.
- **Integration role:** Validates device lifecycle stability across mixed consumers (multiple devices, multiple iothreads, NBD + guest device).
- **Risks:** Event wait only on `DEVICE_DELETED`; limited validation of backend ref lifetimes beyond no-error.
- **Study notes:** Good reusable patterns for structured QMP hotplug tests.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/240.out`
- **Purpose evidence:** All QMP ops succeed in all 4 tests; unittest reports `OK`.
- **Key observed contracts:** Replug works; shared-read-only node attach/detach works; NBD export plus device attach works.
- **Integration signal:** Confirms no runtime conflict in these sharing modes.
- **Risk:** No negative-path assertions.
- **Study note:** Output traces exact API sequence per scenario.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/241`
- **Purpose:** Tests NBD export/client handling of unaligned raw image tail under different sector-alignment assumptions.
- **Important symbols/config:** 1000-byte raw file, server over UNIX socket, natural vs forced probing alignment, client format inference case.
- **Dependencies:** `common.nbd`, `QEMU_NBD`, Linux.
- **Integration role:** Guards against incorrect overread/mapping behavior near unaligned EOF.
- **Risks:** Some intended client-overread cases noted but not covered due server rounding behavior.
- **Study notes:** Distinguishes metadata map behavior when min block is 1 vs 512.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/241.out`
- **Purpose evidence:** Natural/client-forced alignment preserves 1000+24 split; server-forced sector alignment maps full 1024 data.
- **Key observed contracts:** Export size rounded to 1024; warning appears when server probes raw format.
- **Integration signal:** qemu-img/qemu-io maps remain consistent with advertised alignment.
- **Risk:** Server export flags/wording may vary.
- **Study note:** Demonstrates practical effect of min-block advertisement on map granularity.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/242`
- **Purpose:** Verifies qcow2 bitmap info reporting (human + JSON), flags (`auto`, `in-use`), and handling of unknown bitmap flags.
- **Important symbols/config:** direct byte toggle at `flag_offset=0x5000f`, `bitmap_flag_unknown=0x4`, persistent/non-persistent/disabled combinations.
- **Dependencies:** Python file I/O + struct, `qemu-img info --force-share`, VM bitmap QMP operations.
- **Integration role:** Contracts for introspection tooling and metadata validation strictness.
- **Risks:** Offset hardcoding assumes specific cluster/layout for created image.
- **Study notes:** Unknown bitmap flag intentionally makes image fail open due violated constraints.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/242.out`
- **Purpose evidence:** Shows bitmap appearance only for persistent entries; `in-use` visible while VM open; unknown flag triggers open failure.
- **Key observed contracts:** Human and JSON outputs stay aligned on flag sets.
- **Integration signal:** Confirms strict bitmap metadata validation path.
- **Risk:** Flag ordering in output could change.
- **Study note:** Clear demonstration of transient `in-use` flag semantics.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/243`
- **Purpose:** Compares qcow2 `preallocation` modes (`off/metadata/falloc/full`) for both inline data and external data file setups.
- **Important symbols/config:** measures logical file size (`du -b`) and disk usage threshold (`du -B1` low/high); `extent_size_hint=0`.
- **Dependencies:** Linux `du`, qcow2 + optional external data file feature.
- **Integration role:** Ensures preallocation options map to expected allocation behavior without asserting filesystem-specific exact bytes.
- **Risks:** Coarse low/high thresholds can miss subtle regressions.
- **Study notes:** External data mode moves most space behavior to `.data` file while qcow2 metadata file stays small.

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/243.out`
- **Purpose evidence:** `off/metadata` keep low disk usage; `falloc/full` high usage; with external data file, high usage shifts mainly to data file for data preallocation modes.
- **Key observed contracts:** qcow2 metadata size differs substantially between internal vs external data cases.
- **Integration signal:** Confirms intended semantics of each preallocation mode.
- **Risk:** Exact `du` numbers filesystem-dependent.
- **Study note:** Good quick reference table for storage impact expectations.

---

### FILE: `sources/virtualization-containers/qemu/tests/qemu-iotests/244`
- **Purpose:** Broad qcow2 external-data-file test suite: open semantics, conflicting features, map/zero/discard behavior, copy offload, flush propagation, `data_file_raw`, and `keep_data_file`.
- **Important symbols/config:** `data_file`, `data_file_raw`, `keep_data_file`, amend/remove data file name, internal snapshot attempt, blkdebug flush error injection, blockdev-create with pre-existing raw data file.
- **Dependencies:** `common.rc/filter/qemu`, Linux, qcow2 compat 1.1, copy-offload capability optional.
- **Integration role:** Central compatibility/regression coverage for external data file semantics across CLI/QMP operations and safety constraints.
- **Risks:** Very broad test with many environment-dependent branches (copy offload, FS behavior); message/output sensitivity high.
- **Study notes:** Key conceptual split:
  - `data_file_raw=off`: qcow2 metadata can represent zero/discard without mutating raw data file bytes.
  - `data_file_raw=on`: qcow2 view must match raw file contents, imposing stricter preallocation/keep-data constraints.

