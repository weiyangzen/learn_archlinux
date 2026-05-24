# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/289

Source group: `group-036883-33cedbf7aaf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/271`
Purpose: exhaustive qcow2 `extended_l2` behavioral/regression test across write/zero/unmap/discard/compress/rebase/snapshot/concurrency/corruption/resize/measure/amend paths.

Important symbols/config: `_run_test`, `_verify_l2_bitmap`, `_reset_img`, `l2_offset`, `alloc`/`zero` expected bitmaps, `use_backing_file` loop, raw mirror image for data parity checks, direct metadata mutation (`poke_file*`).

Dependencies: `common.rc`, `common.filter`, `qemu-img`, `qemu-io`, qcow2 tooling helpers (`peek_file_be`, `_check_test_img`, etc.), Linux/file or nfs protocol support.

Integration role: high-surface qcow2 metadata correctness guard; validates both data semantics and internal L2 bitmap transitions, including error/repair paths and rebase/snapshot edge cases.

Risks/study notes: very stateful and brittle to metadata layout assumptions (`l2_offset` hardcoding); large scenario matrix can hide minimal reproducer for a failure; TODO comments indicate known non-ideal behavior (compressed partial zero handling).

## `sources/virtualization-containers/qemu/tests/qemu-iotests/271.out`
Purpose: golden output for test 271 confirming expected L2 entry/bitmap evolution and error text.

Important symbols/config: repeated `L2 entry #N: <entry> <bitmap>`, corruption diagnostics, `qemu-img measure` numeric expectations, rebase map JSON/human output.

Dependencies: output filters normalize perf/timestamps/paths.

Integration role: diff oracle for metadata semantics across many qcow2 codepaths.

Risks/study notes: intentionally huge; small logic changes can cause broad output churn; partial reliance on exact error wording.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/272`
Purpose: regression for compressed qcow2 write placement above 4 GiB (historical 32-bit compressed sector mask bug).

Important symbols/config: `cluster_size=2M`, `refcount_bits=2`, manual refcount block bit pattern write (`0x55…`) over first 4 GiB coverage, compressed write `write -c`.

Dependencies: qcow2 internals, `peek_file_be/poke_file`, `qemu-img check`.

Integration role: protects refcount accounting correctness for large-offset compressed clusters.

Risks/study notes: synthetic metadata mutation; assumptions about header offsets/refcount layout.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/272.out`
Purpose: expected result for test 272.

Important symbols/config: successful compressed write plus check reporting leaked clusters only (`2044 leaked clusters`), no corruption.

Dependencies: filtered output stability.

Integration role: ensures regression fix avoids duplicate references/corruption.

Risks/study notes: leak count is part of expected synthetic setup, not product defect.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/273`
Purpose: regression for multiple `blockdev-snapshot` operations with qcow2 nodes opened using `backing:null`.

Important symbols/config: explicit block graph (`base/mid/top` + file nodes), helper `run_qemu`, QMP sequence: capabilities, two snapshots, query node list/graph.

Dependencies: QMP, Linux, qcow2, file/fuse protocol; output filters for node IDs.

Integration role: verifies block graph/backing resolution consistency under repeated snapshot transitions.

Risks/study notes: reference output includes full graph/node metadata, so graph model changes can break diff.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/273.out`
Purpose: expected QMP/graph output for 273.

Important symbols/config: `query-named-block-nodes` and `x-debug-query-block-graph` edges/nodes validate final topology.

Dependencies: filters abstract IDs/timestamps.

Integration role: asserts no accidental extra nodes/permissions in chain.

Risks/study notes: verbose output sensitive to schema expansions.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/274`
Purpose: tests short backing/overlay chain semantics for commit and resize/preallocation edge cases.

Important symbols/config: `create_chain()`, `create_vm()`, sizes (`1M` short / `2M` long), commit variants (`qemu-img`, HMP `commit`, QMP active commit), resize matrix over preallocation modes and large/unaligned sizes.

Dependencies: Python `iotests` framework, QMP jobs/events.

Integration role: guards overlap/truncation math and allocation/zeroing behavior when top/base sizes differ.

Risks/study notes: heavy combinatorics; behavior intentionally allows pragmatic over-zeroing beyond strict minimum.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/274.out`
Purpose: expected data/allocation/map results and commit job events for 274.

Important symbols/config: allocation status (`alloc`), map JSON regions, active-commit event offsets/lengths.

Dependencies: filters normalize timings/IDs.

Integration role: confirms consistent visible data and allocation extents after each commit/resize mode.

Risks/study notes: map fragmentation details may shift with allocator changes.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/277`
Purpose: NBD client reconnection test with injected server-side disconnects.

Important symbols/config: `nbd-fault-injector.py` config (`event`, `when=after`), client reconnect setting `reconnect-delay=7`, staged server restart.

Dependencies: subprocess, unix socket, external injector script, qemu-io NBD image-opts.

Integration role: validates reconnect recovery and write completion after mid-I/O disconnect.

Risks/study notes: timeout/race sensitive; depends on injector behavior and local scheduling.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/277.out`
Purpose: expected reconnection narrative.

Important symbols/config: first disconnect on `data`, second on `reply`, client eventually writes full 3 MiB.

Dependencies: deterministic log lines from injector/client.

Integration role: quick sanity for reconnect path.

Risks/study notes: brittle if injector messages change.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/279`
Purpose: verify `qemu-img info --backing-chain` works identically with plain path vs `--image-opts`.

Important symbols/config: 3-layer chain (`base/mid/top`), dual info invocations, format set includes `qcow qcow2 vmdk qed`.

Dependencies: `common.rc/filter`, backing-capable formats, Linux.

Integration role: ensures image-opts parser/path doesn’t alter backing chain traversal.

Risks/study notes: intentionally minimal content check; greps out backing format lines.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/279.out`
Purpose: expected chain listing for both invocation styles.

Important symbols/config: identical top→mid→base virtual sizes.

Dependencies: filtered path placeholders.

Integration role: confirms parity between CLI modes.

Risks/study notes: low risk; mostly CLI compatibility guard.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/280`
Purpose: regression for external snapshot workflow after migration-to-file (`postmigrate`) including commit.

Important symbols/config: migration events enabled, `migrate uri=exec:cat>/dev/null`, `blockdev-create/add/snapshot`, `cont`, `block-commit`.

Dependencies: qcow2/file on Linux, iothread + virtio-blk setup, QMP job handling.

Integration role: validates block graph mutation and job execution while VM is postmigrate then resumed.

Risks/study notes: migration state timing can be flaky; small snapshot size (1 MiB) is synthetic.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/280.out`
Purpose: expected QMP event/job transcript for 280.

Important symbols/config: MIGRATION statuses (`setup/active/device/completed`), query-status `postmigrate`, commit job ready/completed.

Dependencies: event filtering.

Integration role: proves workflow completes without hangs/errors.

Risks/study notes: event ordering assumptions matter.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/281`
Purpose: unittest suite for blockdev + IOThread interactions (multiple historical bug regressions).

Important symbols/config: classes `TestDirtyBitmapIOThread`, `TestNBDMirrorIOThread`, `TestExternalSnapshotAbort`, `TestBlockdevBackupAbort`, `TestYieldingAndTimers`; key ops include `x-blockdev-set-iothread`, NBD reconnect/open timers, transaction aborts.

Dependencies: `iotests.QMPTestCase`, `QemuStorageDaemon`, NBD server/export, timing (`sleep`).

Integration role: catches threading/context migration bugs, transaction rollback stability, timer lifecycle after node deletion.

Risks/study notes: timer tests rely on sleeps; can under-detect if timing misses issue window.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/281.out`
Purpose: aggregate unittest pass summary.

Important symbols/config: `Ran 6 tests OK`.

Dependencies: unittest harness.

Integration role: quick health signal for IOThread regression bucket.

Risks/study notes: no per-test log detail in golden.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/282`
Purpose: ensure `qemu-img create` cleans up image file on LUKS create failure due to non-UTF8 secret.

Important symbols/config: crafted secret bytes `\x3a\x3c\x3b\xff`, checks both fresh and pre-existing target file deletion.

Dependencies: LUKS format support, `common.rc/filter`.

Integration role: validates failure-path filesystem hygiene.

Risks/study notes: relies on exact UTF-8 validation behavior.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/282.out`
Purpose: expected error and file-cleanup flow.

Important symbols/config: `Data from secret sec0 is not valid UTF-8` appears twice; test ends done.

Dependencies: stable error string.

Integration role: confirms cleanup for both non-existing and existing file cases.

Risks/study notes: sensitive to wording changes.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/283`
Purpose: regression for copy-before-write permission conflict in backup graph plus filter cleanup after finalize.

Important symbols/config: constructed side-parent write-perm conflict (`other` on `base`), expected `blockdev-backup` failure; second phase uses `filter_node_name=backup-filter`, `auto_finalize/dismiss=false`, then checks filter removal.

Dependencies: QMP block graph, job lifecycle events.

Integration role: prevents crash/invalid backup start in unsupported topology; verifies temporary filter teardown correctness.

Risks/study notes: graph permission model changes can alter failure text/mechanics.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/283.out`
Purpose: expected conflict error and post-finalize filter disappearance evidence.

Important symbols/config: permission conflict `GenericError`; `qemu-io backup-filter` returns not found after finalize.

Dependencies: QMP/HMP output formatting.

Integration role: proves both rejection and cleanup behavior.

Risks/study notes: exact error message is strict.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/284`
Purpose: refcount check regression on encrypted qcow2 (LUKS) across tiny/normal cluster sizes.

Important symbols/config: `SECRET=astrochicken`, image-opts open (`encrypt.key-secret`), loop cluster sizes `512/2048/32768`, repeated `qemu-img check` around writes.

Dependencies: working LUKS, qcow2, Linux.

Integration role: ensures encryption path does not break refcount integrity operations.

Risks/study notes: very basic I/O coverage, mostly metadata consistency smoke.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/284.out`
Purpose: expected no-error checks for each cluster size.

Important symbols/config: `No errors were found on the image.` repeated after writes.

Dependencies: filtered perf lines.

Integration role: validates regression remains fixed.

Risks/study notes: absence of negative-path assertions.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/286`
Purpose: verify `qemu-img snapshot -l` output field separation/format with large VM state size.

Important symbols/config: very long snapshot name, VM with `-m 512` to ensure MB-scale vmstate, output-tokenization via `tr/sed/gsed`.

Dependencies: qcow2 internal snapshots, QEMU monitor helpers.

Integration role: output-format regression guard for tooling/parsers consuming `snapshot -l`.

Risks/study notes: format-only; relies on field order staying stable.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/286.out`
Purpose: expected structure token labels.

Important symbols/config: final line explicitly lists eight parsed fields.

Dependencies: monitor interaction and normalized output.

Integration role: catches accidental spacing/column format breakage.

Risks/study notes: locale/date format changes could affect parsing.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/287`
Purpose: qcow2 zstd compression feature tests (feature bits, header values, read/write correctness, convert behavior).

Important symbols/config: `compression_type=zstd/zlib`, incompatible feature bit 3 manipulation via `qcow2.py`, header byte at offset 104, boundary reads, incompressible+compressible data convert/compare.

Dependencies: zstd-enabled qcow2 build, qcow2.py helper, `dd`, qemu-img/qemu-io.

Integration role: validates on-disk compatibility signaling and functional I/O for zstd compressed clusters.

Risks/study notes: skip logic tied to exact unsupported-message text.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/287.out`
Purpose: expected outputs for zstd/zlib bit checks and I/O correctness.

Important symbols/config: incompatible_features `[]` vs `[3]`, header values `0/1`, boundary hex reads, final `Images are identical.`

Dependencies: filtered throughput and timestamps.

Integration role: golden proof of feature flag semantics and data integrity.

Risks/study notes: header dump format changes can break comparisons.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/288`
Purpose: `qemu-img measure` tests for LUKS, including created-size validation and input-image mode.

Important symbols/config: `SECRET`, 1 GiB size, preallocation=falloc case, post-write stat checks.

Dependencies: LUKS format, `stat`, `common.pattern` filters.

Integration role: ensures measure predictions match actual file sizing behavior.

Risks/study notes: environment filesystem may affect sparse/allocation accounting perception, but file-size checks are deterministic.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/288.out`
Purpose: expected numeric measure and file-size outputs.

Important symbols/config: `required/fully allocated size: 1075810304` repeated; image size unchanged after minor write.

Dependencies: filtered I/O rates.

Integration role: confirms measure consistency across modes and with input raw image.

Risks/study notes: hardcoded numbers tied to current LUKS header/layout.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/289`
Purpose: qcow2 v3 error-path test ensuring external data clusters are not wrongly freed on allocation failure.

Important symbols/config: `blkdebug` injects `write_aio` EIO once, image with `data_file=...`, custom JSON node stack to place blkdebug under data-file path.

Dependencies: qcow2 compat 1.1, external data file support, blkdebug.

Integration role: protects abort/rollback correctness for failed allocations with external data files.

Risks/study notes: highly dependent on block graph layering and injection point.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/289.out`
Purpose: expected failure then clean `qemu-img check`.

Important symbols/config: `write failed: Input/output error` followed by `No errors were found on the image.`

Dependencies: filtered output.

Integration role: validates no metadata corruption/leak from failed write path.

Risks/study notes: minimal evidence; does not inspect external data file contents directly.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/290`
Purpose: compare `qemu-io discard` semantics between qcow2 v2 (`compat=0.10`) and v3 (`1.1`), with and without backing file.

Important symbols/config: loops compat versions, full-image write+discard+read checks, map inspection, backing image prefilled with `0xff`.

Dependencies: qcow2, file/fuse, Linux; unsupported imgopts to isolate behavior.

Integration role: regression guard for discard semantics and backing-data exposure prevention.

Risks/study notes: semantic differences are intentional and version-dependent; test codifies that contract.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/290.out`
Purpose: expected read/map outcomes by compat/backing scenario.

Important symbols/config: without backing both variants map empty after discard; with backing, v2 keeps allocation/data from top while v3 becomes unmapped/zeroed.

Dependencies: filtered outputs.

Integration role: captures user-visible discard behavior divergence.

Risks/study notes: map formatting or allocator behavior shifts may alter lines.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/292`
Purpose: resize regression for qcow2 overlay with backing: shrink then regrow within same cluster should produce zero tail, not backing data.

Important symbols/config: backing written `0x11`, top written `0x22`, resize `1M -> 520k -> 567k`, reads over old/new ranges, map check.

Dependencies: qcow2 with backing, no external data file.

Integration role: verifies safe zeroing semantics after shrink/grow to prevent stale backing exposure.

Risks/study notes: cluster-size assumptions implicit in “same cluster” comment.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/292.out`
Purpose: expected successful reads (`0x22` then zeros) and map extent after resize.

Important symbols/config: mapped length `0x8dc00` reflects regrown allocation coverage.

Dependencies: filtered paths/perf.

Integration role: confirms security/correctness of truncation-growth path.

Risks/study notes: map extent can vary if allocation policy changes.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/293`
Purpose: extensive CLI key-management tests for LUKS (raw or qcow2+LUKS) via `qemu-img amend`.

Important symbols/config: secrets `sec0..sec4`, keyslot operations (add/erase by slot or old-secret), force semantics, last-key protection, negative cases (full keyslots, invalid secret).

Dependencies: working LUKS, qemu-io image-opts with key-secret.

Integration role: validates encryption key lifecycle safety and admin workflows.

Risks/study notes: very long script with many state transitions; hard to debug failures without step-by-step slot introspection.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/293.out`
Purpose: expected success/failure messages for all key-management scenarios.

Important symbols/config: key errors (`Invalid password`, `all keyslots are in use`, refusal to erase last secret, overwrite requires force).

Dependencies: exact qemu-img/qemu-io error strings.

Integration role: golden behavioral contract for keyslot policy enforcement.

Risks/study notes: error wording drift can create noisy failures.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/294`
Purpose: verify erased LUKS key material cannot be resurrected by restoring old header copy.

Important symbols/config: backup first 4 KiB header via `dd`, erase slot 0, restore header, re-test key0/key1.

Dependencies: LUKS, keyslot amend, raw block file operations.

Integration role: security regression test for anti-rollback behavior of key material handling.

Risks/study notes: assumes key material destruction beyond header metadata alone.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/294.out`
Purpose: expected proof that key0 stays invalid after header restore; key1 remains valid.

Important symbols/config: key0 unlock failure before and after restore.

Dependencies: stable unlock failure message.

Integration role: confirms erased-key irrecoverability.

Risks/study notes: narrow scenario; does not test partial corruption variants.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/295`
Purpose: QMP-based encrypted key management tests (`x-blockdev-amend`) for raw LUKS and qcow2+LUKS.

Important symbols/config: `Secret` helper class, methods `addKeyQmp/eraseKeyQmp/openImageQmp`, tests `testChangeKey`, `testOldPassword`, `testUseForceLuke`.

Dependencies: QMP jobs (`job_add_key/job_erase_key`), object-add secrets.

Integration role: API-level regression coverage complementary to CLI amend tests.

Risks/study notes: some tests rely on expected job failure side effects; typo `testUseForceLuke` naming only cosmetic.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/295.out`
Purpose: expected job lifecycle and failure strings for 295 tests.

Important symbols/config: repeated `job-dismiss`, expected failures for wrong password/overwrite/no-last-key erase.

Dependencies: unittest runner output + QMP logs.

Integration role: verifies both success and protected-failure behavior via QMP jobs.

Risks/study notes: event/log ordering can vary slightly across versions.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/296`
Purpose: test encryption key management under multi-process image sharing/locking constraints.

Important symbols/config: two VMs (`vm1/vm2`), key add via QMP and CLI, `blockdev-reopen`, guest users with `share-rw` toggles, tests on lock failures.

Dependencies: raw LUKS only, QMP `object-add`, lock manager semantics.

Integration role: ensures key amendments and device attachment respect cross-process locks/sharing policy.

Risks/study notes: lock error semantics may differ across platforms/filesystems.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/296.out`
Purpose: expected lock-related failures and overall unittest pass.

Important symbols/config: `Failed to get shared "consistent read" lock`, `Failed to get "write" lock`, one readonly error.

Dependencies: QMP error text, unittest harness.

Integration role: validates mutual exclusion and share-rw behavior.

Risks/study notes: lock messages are user-visible contract and brittle to phrasing changes.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/297`
Purpose: meta-test running Python linters (`pylint`, `mypy`) over iotests suite.

Important symbols/config: `check_linter`, `linters.get_test_files()`, `MYPYPATH` from `PYTHONPATH`, graceful notrun if linter absent.

Dependencies: `linters.py`, external tools, configs (`mypy.ini`, `pylintrc`).

Integration role: style/type quality gate integrated into iotests framework.

Risks/study notes: environment-dependent tool availability/version differences.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/297.out`
Purpose: expected minimal headings when linters run cleanly.

Important symbols/config: only `=== pylint ===` and `=== mypy ===`.

Dependencies: suppressed output mode for success.

Integration role: keeps golden output stable while still failing on linter errors.

Risks/study notes: absence of output gives little debugging context when failures happen.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/298`
Purpose: tests `preallocate` filter behavior with qemu-io, VM writes, snapshot/commit, reopen options, and truncate modes.

Important symbols/config: `drive_opts` stack includes `preallocate` filter, `check_big/check_small`, `prealloc-size/prealloc-align` reopen test, truncate comparison against reference disk.

Dependencies: required format feature `preallocate`, Python unittest/QMP/HMP utilities.

Integration role: validates preallocation growth/shrink behavior and metadata health under common operations.

Risks/study notes: file-size/block-count assertions allow tolerances (acknowledged leaks/alignment effects), so subtle inefficiencies may pass.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/298.out`
Purpose: aggregate unittest success.

Important symbols/config: `Ran 13 tests OK`.

Dependencies: unittest framework.

Integration role: quick pass/fail for preallocate filter regression set.

Risks/study notes: no detailed case output in golden.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/299`
Purpose: ensure VM shutdown behaves correctly when an NBD export includes a dirty bitmap.

Important symbols/config: node `disk` (`null-co`), bitmap `bitmap0`, `nbd-server-start/add`, external `qemu-io` read through exported URI.

Dependencies: QMP NBD server, unix socket.

Integration role: regression guard for teardown/lifecycle interactions between bitmap export and shutdown.

Risks/study notes: minimal functional check; mostly lifecycle smoke.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/299.out`
Purpose: expected QMP command success and NBD read result.

Important symbols/config: successful read `512/512`.

Dependencies: path filters.

Integration role: proves server/export usable before shutdown.

Risks/study notes: shutdown itself not explicitly logged; inferred by test completion.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/300`
Purpose: extensive migration dirty-bitmap alias mapping test suite (src/dst aliases, errors, transforms, cross-mapping).

Important symbols/config: base class `TestDirtyBitmapMigration`, mapping schema (`node-name/alias/bitmaps/transform`), `set_mapping`, `to_hmp_mapping`, multiple subclasses for positive and negative scenarios.

Dependencies: two VMs with migration socket, migration capabilities `dirty-bitmaps` + `events`, debug hash command.

Integration role: canonical coverage for bitmap name/node translation and validation rules during migration.

Risks/study notes: high complexity; many strict error-string assertions; random dirtying still deterministic via hash compare per test run.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/300.out`
Purpose: aggregate pass for large mapping suite.

Important symbols/config: `Ran 39 tests OK`.

Dependencies: unittest harness.

Integration role: confidence signal for bitmap migration mapping subsystem.

Risks/study notes: no per-scenario trace in golden output.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/301`
Purpose: qcow backing-file warning/validation behavior tests, including mismatch/`-u` bypass and commit restrictions.

Important symbols/config: qcow format only, tests for missing backing format warning, wrong backing format (`vmdk`, `garbage`), raw backing cases, commit to raw backing type-change refusal.

Dependencies: qemu-img create/info/convert/commit, Linux/file protocol.

Integration role: enforces safety checks around backing metadata and prevents unsafe commit transformations.

Risks/study notes: intentionally exercises warning/error UX; output wording-sensitive.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/301.out`
Purpose: expected warnings/errors and final info displays for 301.

Important symbols/config: warnings for missing backing format, invalid descriptor errors, `-u` behavior differences, commit failure `Operation not permitted`.

Dependencies: filtered names/formats.

Integration role: verifies command-line validation and runtime protections.

Risks/study notes: diagnostics may vary with parser changes.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/302`
Purpose: test converting qcow2-compressed image directly into a tar/OVA via NBD raw export offset.

Important symbols/config: tar member offset math, `qemu_img_measure` for worst-case reservation, `qemu-nbd --offset`, convert `-c` into NBD URI, post-check/compare, final tar metadata verification.

Dependencies: Python `tarfile`, `qemu_nbd_popen`, qemu-img/qemu-io helpers.

Integration role: validates practical streaming workflow where destination container layout requires in-place overwrite and later shrink.

Risks/study notes: depends on tar internals (explicit `tar.members` manipulation for Python 3.13 behavior), offset arithmetic critical.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/302.out`
Purpose: expected logs for NBD-export conversion and final OVA member table.

Important symbols/config: target raw export virtual size, converted qcow2 check and end offset (`393216`), identical compare, tar contents with disk offset/size.

Dependencies: filtered socket/path data.

Integration role: proves conversion-in-container workflow correctness.

Risks/study notes: measured sizes may shift with qcow2 metadata defaults/compression type.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/303`
Purpose: test qcow2 metadata dumping (`qcow2.py dump-header`) including bitmap extensions and JSON output, across zlib/zstd.

Important symbols/config: helper `create_bitmap`, two bitmaps with different granularity/disabled state, dump in text then JSON.

Dependencies: qcow2.py helper, zstd support check, qemu-img bitmap subcommand.

Integration role: validates metadata inspection tooling for header/extensions/bitmap directory parsing.

Risks/study notes: tooling-format test; may fail with benign formatting changes.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/303.out`
Purpose: expected textual and JSON header/extension dumps.

Important symbols/config: feature/bitmaps header extensions, bitmap table types (`serialized`, `all-zeroes`), zstd case with incompatible feature bit set numeric `8`.

Dependencies: stable dump format.

Integration role: golden reference for dump parser output fidelity.

Risks/study notes: large structured output sensitive to key ordering/format.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/304`
Purpose: dirty-bitmap backup test with image size unaligned to bitmap granularity.

Important symbols/config: image length `4097`, writes split into `4096 + 1`, `drive-backup sync=full`, compare source/target.

Dependencies: qcow2/file, VM + HMP qemu-io.

Integration role: ensures full backup handles trailing unaligned byte correctly.

Risks/study notes: does not test incremental bitmap semantics directly despite title wording.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/304.out`
Purpose: expected final compare result.

Important symbols/config: `Images are identical.`

Dependencies: qemu-img compare.

Integration role: confirms backup correctness on unaligned-size edge.

Risks/study notes: minimal diagnostics if failure occurs.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/305`
Purpose: test write error handling when one request needs multiple allocations crossing refcount block boundaries and one boundary is corrupted.

Important symbols/config: tiny `cluster_size=1k`, `refcount_bits=64`, crafted corruption of second refcount block pointer, reallocation attempt over holes at 121k/123k.

Dependencies: qcow2 metadata helpers (`peek_file_be/poke_file`), qemu-io.

Integration role: validates corruption detection and failure behavior during partial multi-allocation write path.

Risks/study notes: manual corruption and hardcoded offsets make assumptions about on-disk layout.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/305.out`
Purpose: expected corruption detection and I/O failure output.

Important symbols/config: `Refblock offset ... unaligned` corruption mark, `write failed: Input/output error`.

Dependencies: filtered formatting.

Integration role: confirms write path aborts safely on refcount-table corruption.

Risks/study notes: exact corruption wording may change with diagnostics updates.

