# Research: sources/base-system/libarchive/libarchive/test/test_compat_solaris_pax_sparse_1.pax.Z.uu

Source group: `group-003648-a21f718d7bfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `test_compat_lzip_3.lz.uu`
- **Purpose:** UU-encoded compressed fixture (`.lz`) for lzip compatibility tests.
- **Important symbols/config:** No C symbols; payload is opaque encoded binary.
- **Dependencies:** Decoded by test harness helper (`extract_reference_file`) and then by libarchive lzip filter support.
- **Integration role:** Provides a reproducible corpus for regression/compat behavior checks (likely stream/layout edge case by numbered variant `3`).
- **Risks:** Binary fixture drift or accidental text edits will silently break decode/extract semantics.
- **Study notes:** Decode + inspect with `uudecode`/`file`/`tar -t` to document exact archive structure and edge-case intent.

### FILE: `test_compat_lzip_4.tlz.uu`
- **Purpose:** UU-encoded `.tlz` (tar+lzip) fixture for compatibility testing.
- **Important symbols/config:** Data-only artifact; no code-level symbols.
- **Dependencies:** Same harness decode path; requires lzip and tar format readers in libarchive.
- **Integration role:** Adds another lzip variant (`4`) to broaden coverage beyond base `.lz` stream cases.
- **Risks:** Hard to review in code review due to opaque encoding; corruption detection happens late at runtime.
- **Study notes:** Verify whether this is single vs multi-stream and whether it includes trailing bytes or unusual headers.

---

### FILE: `test_compat_lzma.c`
- **Purpose:** Validates libarchive read compatibility for several legacy/variant LZMA tar streams.
- **Important symbols/config:**
  - `compat_lzma(const char *name)` shared validator.
  - `DEFINE_TEST(test_compat_lzma)` runs 3 fixture variants.
  - Expected entry order: `f1,f2,f3,d1/f1,d1/f2,d1/f3`.
  - Filter/format assertions: `ARCHIVE_FILTER_LZMA`, `ARCHIVE_FORMAT_TAR_USTAR`.
  - Handles platform-limited lzma support via `ARCHIVE_WARN` + `skipping(...)`.
- **Dependencies:** `test.h` assertion macros; libarchive read API (`archive_read_support_filter_all`, `archive_read_support_filter_lzma`, `archive_read_next_header`, etc.); reference fixtures.
- **Integration role:** Protects backward compatibility for:
  - trailing junk acceptance,
  - `lzma -e` header variant,
  - LZMA SDK `-d12` variant.
- **Risks:** Strict entry ordering and exact format expectations can fail if fixture generation changes.
- **Study notes:** The embedded shell recipe is critical provenance for regenerating canonical fixtures.

### FILE: `test_compat_lzma_1.tlz.uu`
- **Purpose:** Fixture for LZMA-compat case 1.
- **Important symbols/config:** Embedded note indicates unrelated trailing junk appended.
- **Dependencies:** LZMA filter + tar reader.
- **Integration role:** Verifies reader stops/handles end-of-stream correctly despite trailing data.
- **Risks:** If decoder behavior tightens/loosens, this case catches regressions.
- **Study notes:** Keep as immutable golden input; trailing text is intentional.

### FILE: `test_compat_lzma_2.tlz.uu`
- **Purpose:** Fixture for `lzma -e` compatibility case.
- **Important symbols/config:** Variant expected to differ in stream properties (commented in test C).
- **Dependencies:** Same decode/read path.
- **Integration role:** Ensures support for older non-default LZMA encoding mode.
- **Risks:** Parser assumptions on LZMA property bytes.
- **Study notes:** Useful to compare header bytes against case 1/3.

### FILE: `test_compat_lzma_3.tlz.uu`
- **Purpose:** Fixture for LZMA SDK `-d12` compatibility case.
- **Important symbols/config:** Data-only variant with non-default property bytes.
- **Dependencies:** Same harness.
- **Integration role:** Guards SDK-origin stream compatibility.
- **Risks:** Subtle decoder property parsing regressions.
- **Study notes:** Good candidate for byte-level fixture annotation in docs.

---

### FILE: `test_compat_lzop.c`
- **Purpose:** Verifies libarchive can read lzop-compressed tar fixtures across block-layout variants.
- **Important symbols/config:**
  - `DEFINE_TEST(test_compat_lzop)` with three samples.
  - `archive_read_support_filter_lzop()` warning-path skip logic.
  - Asserts filter `ARCHIVE_FILTER_LZOP`, format `ARCHIVE_FORMAT_TAR_USTAR`.
  - Checks entry names/sizes for multi-block sample (`file1`, `file2`, `file3`).
- **Dependencies:** libarchive read/filter APIs, `test.h`, `.lzo` fixtures.
- **Integration role:** Regression coverage for one-block, multi-block, and trailing-junk behaviors.
- **Risks:** Depends on stable fixture contents/sizes.
- **Study notes:** Especially relevant for streaming decoder boundary handling.

### FILE: `test_compat_lzop_1.tar.lzo.uu`
- **Purpose:** Single-block lzop tar fixture.
- **Important symbols/config:** Data artifact; expected entry `INSTALL`.
- **Dependencies:** lzop filter support.
- **Integration role:** Baseline lzop readability.
- **Risks:** Opaque binary maintenance burden.
- **Study notes:** Keep checksum metadata externally for integrity tracking.

### FILE: `test_compat_lzop_2.tar.lzo.uu`
- **Purpose:** Multi-block lzop tar fixture.
- **Important symbols/config:** Expected files and sizes asserted in C test.
- **Dependencies:** Block-wise lzop stream handling.
- **Integration role:** Exercises decoder across internal block boundaries.
- **Risks:** Sensitive to accidental recompression changing block structure.
- **Study notes:** Preserve exact compressed form, not just uncompressed tar content.

### FILE: `test_compat_lzop_3.tar.lzo.uu`
- **Purpose:** lzop tar fixture with intentional junk after stream.
- **Important symbols/config:** Data-only; expected `INSTALL` entry and clean EOF at archive layer.
- **Dependencies:** lzop filter EOF handling.
- **Integration role:** Confirms stream termination policy compatible with lzop expectations.
- **Risks:** EOF/trailing-byte policy changes may break compatibility.
- **Study notes:** Pair with explicit comment in fixture provenance docs.

---

### FILE: `test_compat_mac-1.tar.Z.uu`
- **Purpose:** UU-encoded Solaris `compress`-filtered tar fixture for Mac legacy tar behavior.
- **Important symbols/config:** Data-only; consumed by `test_compat_mac_1`.
- **Dependencies:** `compress` filter (`.Z`), tar parser, mac metadata extension parsing.
- **Integration role:** Covers Apple GNU tar extensions from older macOS releases.
- **Risks:** Extended metadata bytes are brittle and easy to invalidate.
- **Study notes:** Should be treated as immutable golden sample from historical environment.

### FILE: `test_compat_mac-2.tar.Z.uu`
- **Purpose:** Fixture for newer macOS bsdtar variant behavior.
- **Important symbols/config:** Data-only; consumed by `test_compat_mac_2`.
- **Dependencies:** Same as above.
- **Integration role:** Validates Apple-customized bsdtar metadata semantics.
- **Risks:** Same brittleness around encoded mac metadata.
- **Study notes:** Compare with `-1` to understand metadata format evolution.

### FILE: `test_compat_mac.c`
- **Purpose:** Tests compatibility with Apple tar variants and mac extended metadata handling.
- **Important symbols/config:**
  - `TESTPATH` very long nested path macro.
  - `test_compat_mac_1()` (Apple GNU tar era) and `test_compat_mac_2()` (Apple bsdtar era).
  - Enables option `archive_read_set_options(a, "mac-ext")`.
  - Uses `archive_entry_mac_metadata(ae, &attrSize)` and validates size/signature bytes.
  - Filter assertion: `ARCHIVE_FILTER_COMPRESS`; format differs (`GNUTAR` vs `USTAR`).
- **Dependencies:** libarchive mac extension support, compress filter, reference fixtures.
- **Integration role:** Ensures legacy Mac archive metadata remains readable cross-platform.
- **Risks:** Hardcoded uid/gid/uname/mtime/metadata lengths can fail on fixture regeneration.
- **Study notes:** Signature check (`\x00\x05\x16\x07...Mac OS X`) is a key interoperability anchor.

---

### FILE: `test_compat_perl_archive_tar.c`
- **Purpose:** Validates reading a tar produced by Perl `Archive::Tar`.
- **Important symbols/config:**
  - `DEFINE_TEST(test_compat_perl_archive_tar)`.
  - Verifies first entry metadata (`file1`, mtime, uid/gid, uname/gname, mode).
  - Asserts `ARCHIVE_FILTER_NONE` and `ARCHIVE_FORMAT_TAR_USTAR`.
- **Dependencies:** base tar parser and fixture file.
- **Integration role:** Cross-ecosystem compatibility coverage (Perl toolchain output).
- **Risks:** Only checks first entry; limited breadth if fixture contains more nuance.
- **Study notes:** Could be extended to iterate full archive if broader behavior is desired.

### FILE: `test_compat_perl_archive_tar.tar.uu`
- **Purpose:** UU-encoded plain tar fixture generated by Perl module.
- **Important symbols/config:** Data-only; no compression layer.
- **Dependencies:** decode + tar reader.
- **Integration role:** Golden sample for Perl interoperability regression test.
- **Risks:** Text-editor modifications can corrupt tar block alignment.
- **Study notes:** Store hash and decoded size in fixture inventory.

---

### FILE: `test_compat_plexus_archiver_tar.c`
- **Purpose:** Ensures compatibility with tar files from older `plexus-archiver` (<=2.6.2) with space-filled uid/gid fields.
- **Important symbols/config:**
  - `DEFINE_TEST(test_compat_plexus_archiver_tar)`.
  - Checks entry path `commons-logging-1.2/NOTICE.txt`.
  - Verifies uid/gid parsed as `0` despite malformed/blank numeric fields.
  - Asserts `ARCHIVE_FILTER_NONE`, `ARCHIVE_FORMAT_TAR_USTAR`.
- **Dependencies:** tar header parser tolerant of non-octal uid/gid field formatting.
- **Integration role:** Prevents regressions in permissive parsing for common Java ecosystem archives.
- **Risks:** Tolerance may conflict with strict parser hardening efforts.
- **Study notes:** This is a policy test for robustness, not strict conformance.

### FILE: `test_compat_plexus_archiver_tar.tar.uu`
- **Purpose:** UU-encoded plain tar fixture exhibiting plexus uid/gid header quirk.
- **Important symbols/config:** Data-only.
- **Dependencies:** decode + tar parser.
- **Integration role:** Reproduces historical malformed-header behavior in a stable artifact.
- **Risks:** If regenerated by different archiver version, quirk may disappear.
- **Study notes:** Preserve provenance (tool/version) with fixture metadata.

---

### FILE: `test_compat_solaris_pax_sparse.c`
- **Purpose:** Tests Solaris `pax` sparse-file compatibility (including leading-hole case).
- **Important symbols/config:**
  - `test_compat_solaris_pax_sparse_1()` and `_2()`.
  - Validates sparse map via `archive_entry_sparse_reset/next`.
  - Reads data with `archive_read_data_block` and asserts no hole bytes returned.
  - Content spot-checks (`'a'` block start, trailing `'c'` bytes).
  - Format assertion: `ARCHIVE_FORMAT_TAR_PAX_INTERCHANGE`; filter `ARCHIVE_FILTER_COMPRESS`.
- **Dependencies:** sparse entry API, data-block streaming API, compress filter, pax parser.
- **Integration role:** Critical regression coverage for sparse extraction correctness and hole semantics.
- **Risks:** Off-by-one bugs in sparse ranges, especially final block boundaries.
- **Study notes:** One of the more behavior-rich compatibility tests; good candidate for fuzz-adjacent scenarios.

### FILE: `test_compat_solaris_pax_sparse_1.pax.Z.uu`
- **Purpose:** Solaris pax sparse fixture with three data blocks and holes.
- **Important symbols/config:** Data-only; used by sparse test #1.
- **Dependencies:** `.Z` filter + pax sparse metadata parser.
- **Integration role:** Exercises mid-file holes and terminal partial block.
- **Risks:** Any recompression/repackaging may alter block offsets, invalidating assertions.
- **Study notes:** Maintain exact byte identity.

### FILE: `test_compat_solaris_pax_sparse_2.pax.Z.uu`
- **Purpose:** Solaris pax sparse fixture where file begins with a hole.
- **Important symbols/config:** Data-only; used by sparse test #2.
- **Dependencies:** same stack as above.
- **Integration role:** Specifically covers leading-hole edge case.
- **Risks:** Parser bugs often appear here; this fixture is high-value.
- **Study notes:** Keep explicit documentation of expected sparse map alongside fixture.

---

### FILE: `test_compat_solaris_tar_acl.c`
- **Purpose:** Validates reading Solaris tar ACL encodings for POSIX.1e and NFSv4 ACLs.
- **Important symbols/config:**
  - ACL expectation tables: `acls0`..`acls4` with type/tag/perm/id/name.
  - `DEFINE_TEST(test_compat_solaris_tar_acl)` reads 4 entries and compares ACL sets via `assertEntryCompareAcls`.
  - Uses `archive_entry_acl_reset(...TYPE_ACCESS/DEFAULT/NFS4)` counts as correctness checks.
  - Also verifies mode synthesis from basic ACLs (`0644`, `0750`).
- **Dependencies:** ACL parsing in libarchive entry layer, Solaris-style tar ACL records, test ACL helper macros/types.
- **Integration role:** Protects cross-platform ACL interoperability and mode/ACL interaction semantics.
- **Risks:** High sensitivity to ACL ordering/count conventions; portability differences in ACL interpretation.
- **Study notes:** This file encodes policy-level expectations; any ACL parser refactor should run this early.

### FILE: `test_compat_solaris_tar_acl.tar.uu`
- **Purpose:** UU-encoded Solaris tar fixture containing POSIX and NFSv4 ACL metadata.
- **Important symbols/config:** Data-only ACL-rich archive.
- **Dependencies:** decode + tar parser + ACL extension parsing.
- **Integration role:** Golden source for ACL compatibility suite.
- **Risks:** Binary fixture corruption is hard to diagnose and can mimic parser bugs.
- **Study notes:** Keep fixture provenance/versioning and expected ACL dumps for easier triage.

