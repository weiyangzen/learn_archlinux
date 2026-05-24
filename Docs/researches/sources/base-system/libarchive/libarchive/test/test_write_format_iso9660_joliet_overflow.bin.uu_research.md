# Research: sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_joliet_overflow.bin.uu

Source group: `group-003674-1ad985323e39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_write_format_gnutar_filenames.c`
- **Purpose:** Regression test for GNU tar long-name handling (issue around exact 512-byte boundaries), for both pathnames and symlink targets.
- **Important symbols/config:** `filename[2048]`; loops `i=0..1999`; `archive_write_set_format_gnutar`; `archive_write_open_memory`; read-back via `archive_read_*`.
- **Dependencies:** `test.h` harness macros (`DEFINE_TEST`, `assertA`, `assertEqualIntA`, etc.), libarchive read/write APIs.
- **Integration role:** Validates gnutar writer+reader round-trip correctness for boundary-length metadata.
- **Risks/study notes:** Catches off-by-one/record-boundary bugs in header/extended-name encoding; tests only single-entry archives per iteration (good isolation, limited multi-entry coverage).

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660.c`
- **Purpose:** Comprehensive ISO9660 writer behavior test across Rock Ridge, Joliet, and raw ISO9660 views.
- **Important symbols/config:** Long filename fixture, deep nested dirs, hardlink/symlink entries, path normalization cases (`..`, duplicate `/`), intentional invalid child-under-file case expecting `ARCHIVE_FAILED`, reader options toggling `rockridge`/`joliet`.
- **Dependencies:** `test.h`, libarchive ISO writer/reader option interface (`archive_read_set_option`), archive entry metadata APIs.
- **Integration role:** End-to-end spec compliance/regression anchor for pathname canonicalization, permissions/timestamps mapping, link semantics, rr_moved behavior.
- **Risks/study notes:** Very assertion-dense and order-dependent; brittle if internal directory ordering logic changes. Excellent reference for expected cross-extension metadata degradation (birthtime loss, mode changes, name truncation/upcasing).

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_boot.c`
- **Purpose:** Verifies bootable ISO generation (El Torito) including descriptor layout and optional boot info table patching.
- **Important symbols/config:** Static byte fixtures (`primary_id`, `boot_id`, `boot_catalog`, `info_table`, `el_torito_signature`); options `boot=boot.img`, optional `boot-info-table`, `pad`.
- **Dependencies:** `test.h`, libarchive ISO write/read APIs, sector-level byte comparisons.
- **Integration role:** Guards low-level on-disk structure correctness, not just logical entry extraction.
- **Risks/study notes:** Highly layout-sensitive (sector numbers hardcoded); valid but fragile against intentional format layout refactors.

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_bugs.c`
- **Purpose:** Crash-regression replay harness for ISO9660 writer bugs found by fuzzing (null deref/underflow/Joliet overflow classes).
- **Important symbols/config:** `replay_iso9660_writer(refname)`; `fuzz_consumer` protocol mirroring custom fuzzer; randomized options and entry types; close path emphasized (“must not crash”).
- **Dependencies:** `test.h`, `test_fuzz_consumer.h`, extracted `.bin` references, libarchive write API.
- **Integration role:** Converts fuzz findings into deterministic CI regressions.
- **Risks/study notes:** Mostly crash-only oracle (few semantic assertions). Good for safety, weaker for correctness drift.

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_empty.c`
- **Purpose:** Ensures “empty” ISO image creation is valid and ignores meaningless root-ish inputs (`.`, `..`, `/`, traversal variants).
- **Important symbols/config:** Fixed expected volume descriptors and `used == 2048*181`; checks large null padding area.
- **Dependencies:** `test.h`, ISO write/read memory APIs.
- **Integration role:** Validates baseline image skeleton generation and path sanitization on input.
- **Risks/study notes:** Heavy byte-for-byte expectations; could fail on benign layout changes.

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_filename.c`
- **Purpose:** Stress-tests filename transformation limits/collision behavior across Rock Ridge, Joliet, and ISO levels 1/2/3/4 (+ `joliet=long`, `!rockridge`).
- **Important symbols/config:** `struct fns` policy fields; `verify_file` duplicate detection; generated filename lengths matrix; symlink target length checks (1/128/255).
- **Dependencies:** `test.h`, archive read option toggles, libarchive filename mangling rules.
- **Integration role:** Core contract test for naming constraints and normalization per extension/level.
- **Risks/study notes:** Assumes deterministic output order and max-length saturation; excellent map of expected limits (8.3, 31, 64, 103, 193/207/255 contexts).

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_joliet_id.c`
- **Purpose:** Regression for Joliet identifier collision avoidance (`":"` vs `"_"` surviving distinctly).
- **Important symbols/config:** Writes both as directories, reads back exact names.
- **Dependencies:** `test.h`, ISO writer default extension behavior.
- **Integration role:** Prevents name canonicalization collisions introduced by Joliet sanitization rules.
- **Risks/study notes:** Minimal but targeted; good sentinel for subtle mapper regressions.

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_joliet_overflow.bin.uu`
- **Purpose:** UUencoded fuzz corpus seed used by ISO9660 bug replay test.
- **Important symbols/config:** Encodes `test_write_format_iso9660_joliet_overflow.bin`.
- **Dependencies:** `extract_reference_file()` in tests; uu-decoding in harness tooling.
- **Integration role:** Repro input for a historical overflow bug class.
- **Risks/study notes:** Opaque binary fixture; value depends on stable decode/extract path.

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_null_deref.bin.uu`
- **Purpose:** UUencoded repro for ISO9660 null-dereference regression.
- **Important symbols/config:** Fixture consumed by `test_write_format_iso9660_null_deref`.
- **Dependencies:** Same reference-file extraction pipeline.
- **Integration role:** Deterministic crash reproducer in CI.
- **Risks/study notes:** Not self-describing; keep paired with replay protocol doc/comment.

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_underflow.bin.uu`
- **Purpose:** UUencoded repro for ISO9660 underflow regression.
- **Important symbols/config:** Fixture consumed by `test_write_format_iso9660_underflow`.
- **Dependencies:** Reference extraction/decoding path.
- **Integration role:** Ensures underflow bug stays fixed.
- **Risks/study notes:** Same opaque-fixture maintenance caveat.

### `sources/base-system/libarchive/libarchive/test/test_write_format_iso9660_zisofs.c`
- **Purpose:** Validates `zisofs` compression decisions and interoperability with normal/bootable ISO images.
- **Important symbols/config:** Three scenarios (`_1/_2/_3`), `archive_write_set_option(...,"zisofs","1")`, optional `boot`; `zisofs_magic` checks, expected sector counts/volume IDs.
- **Dependencies:** `test.h`; platform zlib support path (test skips on `ARCHIVE_FATAL`).
- **Integration role:** Guards compression threshold behavior, decoding correctness, and exclusions (e.g., boot image not zisofs’ed).
- **Risks/study notes:** Platform-conditional; dense fixed-offset assertions may be brittle but provide strong format guarantees.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree.c`
- **Purpose:** Exercises mtree writer options `use-set` and `dironly`, with/without leading `./` in source paths.
- **Important symbols/config:** Two entry tables (`entries`, `entries2`), shared helpers `test_write_format_mtree_sub*`, `/set` line introspection, read-back metadata verification.
- **Dependencies:** `test.h`, mtree write format/options, mtree reader.
- **Integration role:** Baseline coverage for modern mtree emission and parser round-trip behavior.
- **Risks/study notes:** Uses tiny fixed buffer (`buff[4096]`) but dataset is controlled; validates normalization differences between input styles.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_absolute.c`
- **Purpose:** Verifies exact textual mtree output for a fixed tree and full round-trip metadata.
- **Important symbols/config:** Canonical `image` string literal compared byte-for-byte; includes nlink handling.
- **Dependencies:** `test.h`, mtree writer deterministic formatting.
- **Integration role:** Snapshot-style contract test for non-classic mtree output formatting.
- **Risks/study notes:** Very brittle to harmless formatting changes (spacing/order), but intentionally strict.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_absolute_path.c`
- **Purpose:** Confirms absolute input paths are normalized to `./`-prefixed relative paths in mtree output/readback.
- **Important symbols/config:** Writes `.`, `/file`, `/dir`; expects `.`, `./file`, `./dir`.
- **Dependencies:** `test.h`, mtree path canonicalization logic.
- **Integration role:** Security/portability guard against absolute-path leakage in spec output.
- **Risks/study notes:** Small targeted test; good companion to no-separator and dotdot cases.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_classic.c`
- **Purpose:** Validates classic mtree format emission (hierarchical style with `..`) and `dironly` variant.
- **Important symbols/config:** `archive_write_set_format_mtree_classic`; exact `image`/`image_dironly` string snapshots.
- **Dependencies:** `test.h`, classic mtree formatter/parser.
- **Integration role:** Prevents regressions in legacy/classic output compatibility.
- **Risks/study notes:** Snapshot fragility high; useful if classic format stability is required externally.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_classic_indent.c`
- **Purpose:** Same classic mtree checks as above, but with `indent=1`.
- **Important symbols/config:** Option `archive_write_set_format_option(...,"indent","1")`; exact indented output snapshots.
- **Dependencies:** `test.h`, classic formatter indentation path.
- **Integration role:** Locks down pretty-printing mode semantics.
- **Risks/study notes:** Formatting-only strictness can create churn; still valuable for CLI/user-facing stability.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_dotdot.c`
- **Purpose:** Regression for path traversal normalization in mtree output (`..` and repeated slash collapsing).
- **Important symbols/config:** Inputs `dir0/../../dir0/dir1/file1` and `dir0/..//dir0/dir1/file2` expected as `./dir0/dir1/...`.
- **Dependencies:** `test.h`, path canonicalizer shared by mtree writer.
- **Integration role:** Guards against malformed path retention and traversal ambiguity.
- **Risks/study notes:** Important for safety semantics; assumes canonicalization policy remains strict.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_fflags.c`
- **Purpose:** Tests UFS file flags serialization/parsing with and without `/set`.
- **Important symbols/config:** Conditional compile on `UF_IMMUTABLE`/`UF_NODUMP`; options `use-set,!all,flags,type`; checks `archive_entry_fflags`.
- **Dependencies:** `test.h`, platform filesystem flag support.
- **Integration role:** Platform-specific metadata fidelity coverage.
- **Risks/study notes:** Skips on unsupported platforms; cannot guarantee cross-platform behavior.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_no_separator.c`
- **Purpose:** Ensures bare filenames are normalized with `./` prefix and consistent with already-prefixed paths.
- **Important symbols/config:** Writes `noseparator` and `./withseparator`; reads `./noseparator` and `./withseparator`.
- **Dependencies:** `test.h`, mtree path normalization.
- **Integration role:** Stabilizes parser/writer behavior for mixed input path styles.
- **Risks/study notes:** Simple but valuable for interoperability with tools expecting explicit relative prefixes.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_null_deref.bin.uu`
- **Purpose:** UUencoded fuzz regression input for mtree null-deref replay test.
- **Important symbols/config:** Decodes to `test_write_format_mtree_null_deref.bin`.
- **Dependencies:** Reference extraction/uu decode path.
- **Integration role:** Deterministic reproducer for prior crash.
- **Risks/study notes:** Opaque binary fixture; must stay in sync with replay protocol.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_null_deref.c`
- **Purpose:** Fuzzer-protocol replay harness for mtree writer crash regression.
- **Important symbols/config:** Uses `fuzz_consumer`; toggles classic/modern + `all/use-set/indent/dironly`; random entry types including symlink/block/FIFO; close-time traversal is the critical crash surface.
- **Dependencies:** `test.h`, `test_fuzz_consumer.h`, corresponding `.bin` fixture.
- **Integration role:** Converts fuzz crash into stable CI regression.
- **Risks/study notes:** Mostly non-crash oracle; broad input variety but limited semantic validation.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_preset_digests.c`
- **Purpose:** Exhaustive digest behavior matrix for mtree writer when entry digests are absent/preset and data is none/empty/non-empty.
- **Important symbols/config:** Includes private digest API (`archive_digest_private.h`, `__LIBARCHIVE_BUILD`); tests MD5/RMD160/SHA1/SHA256/SHA384/SHA512 with compile-time feature guards.
- **Dependencies:** `test.h`, internal digest contexts, archive entry digest getters/setters.
- **Integration role:** Ensures writer recomputes/overrides digests correctly and preserves consistency across algorithms and data paths.
- **Risks/study notes:** Very large, repetitive test surface; tightly coupled to internal digest API availability/macros and may be maintenance-heavy.

### `sources/base-system/libarchive/libarchive/test/test_write_format_mtree_quoted_filename.c`
- **Purpose:** Verifies mtree escaping of special filename characters (`space`, `#`, `=`, DEL, etc.) and round-trip decoding.
- **Important symbols/config:** Exact expected output `image` with octal escapes; options force attribute emission (`all`, `type`, `mode`).
- **Dependencies:** `test.h`, mtree quoting/unquoting logic.
- **Integration role:** Prevents parser ambiguity and injection-like issues in textual mtree manifests.
- **Risks/study notes:** Snapshot-based formatting check; valuable for correctness/security of manifest tokenization.

