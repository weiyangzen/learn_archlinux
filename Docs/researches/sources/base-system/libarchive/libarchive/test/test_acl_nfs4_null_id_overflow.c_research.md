# Research: sources/base-system/libarchive/libarchive/test/test_acl_nfs4_null_id_overflow.c

Source group: `group-003642-01caf202e11a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/test/.cvsignore`
- **Purpose:** CVS ignore list for generated artifacts in test builds.
- **Important symbols/configuration:** Patterns for archives (`*.tar`, `*.zip`, etc.), build metadata (`.deps`, `.dirstamp`, `.depend`), generated headers/binaries (`archive.h`, `list.h`, `libarchive_test`).
- **Dependencies:** CVS-era workflow; complements build systems that generate these files.
- **Integration role:** Keeps VCS clean when running legacy build/test flows.
- **Risks:** If outdated, new generated files may appear as accidental changes.
- **Study notes:** Historical metadata; modern Git workflows may rely on `.gitignore` instead.

## `sources/base-system/libarchive/libarchive/test/CMakeLists.txt`
- **Purpose:** Defines `libarchive_test` target and test discovery for CMake builds.
- **Important symbols/configuration:** `ENABLE_TEST` gate; massive `libarchive_test_SOURCES`; links `archive_static` + `${ADDITIONAL_LIBS}`; compile defs `LIBARCHIVE_STATIC` and `LIST_H`; `GENERATE_LIST_H(...)`; `DISCOVER_TESTS(...)`; custom target `run_libarchive_test`.
- **Dependencies:** CMake macros/functions (`GENERATE_LIST_H`, `DISCOVER_TESTS`) from project CMake includes; `test_utils` sources.
- **Integration role:** Central registry of test source files; controls whether new tests are actually built/run.
- **Risks:** Missing new test files here silently drops coverage; macro-generated `list.h` coupling means `DEFINE_TEST` naming discipline matters.
- **Study notes:** Source list itself is an index of subsystem coverage (ACL, formats, filters, disk I/O, fuzz/regression).

## `sources/base-system/libarchive/libarchive/test/README`
- **Purpose:** Developer contract for writing tests in this harness.
- **Important symbols/configuration:** `#include "test.h"` first; test function/file naming `test_foo`; `DEFINE_TEST(test_foo)` exact line form; assertion/failure macro usage.
- **Dependencies:** Macro trickery in Make/CMake + test main to auto-collect tests.
- **Integration role:** Prevents registration/runtime breakage by enforcing conventions.
- **Risks:** Violating exact macro conventions can make tests compile but not run.
- **Study notes:** Explicitly encourages platform-conditional skips and cleanup discipline for leak tooling.

## `sources/base-system/libarchive/libarchive/test/read_open_memory.c`
- **Purpose:** Custom in-memory reader backend used by tests to stress `archive_read_open1` callback paths.
- **Important symbols/configuration:** `read_open_memory*` variants (`minimal`, `seek`); callback set (`open`, `read`, `skip`, optional `seek`, `close`); `read_memory_data` with guard-filled `copy_buff`.
- **Dependencies:** libarchive callback API (`archive_read_set_*_callback`, `archive_read_open1`), `__LA_FALLTHROUGH`.
- **Integration role:** Shared helper for tests that need controlled short reads, skip quirks, seek behavior, and overread detection.
- **Risks:** Intentional “mean” skip/read behavior can expose fragile assumptions; helper itself allocates buffers and must be freed via close callback.
- **Study notes:** Guard pattern (`0xA5`) and offset copying are deliberate memory-safety probes.

## `sources/base-system/libarchive/libarchive/test/test.h`
- **Purpose:** Test-suite local header that configures harness identity for libarchive tests.
- **Important symbols/configuration:** `KNOWNREF`, `ENVBASE`, `LIBRARY`, `EXTRA_DUMP`, `EXTRA_ERRNO`, `EXTRA_VERSION`, fallback `__LA_FALLTHROUGH`.
- **Dependencies:** Includes `test_common.h` for shared harness macros/types.
- **Integration role:** Standardizes error/version reporting across all `libarchive/test` units.
- **Risks:** Changing these macros affects diagnostics globally.
- **Study notes:** This is the required first include for every test unit.

## `sources/base-system/libarchive/libarchive/test/test_7zip_filename_encoding.c`
- **Purpose:** Verifies UTF-16 filename/symlink handling for 7zip on native Windows APIs.
- **Important symbols/configuration:** `DEFINE_TEST(test_7zip_filename_encoding_UTF16_win)`; uses `_w` entry APIs (`archive_entry_copy_pathname_w`, `archive_entry_copy_symlink_w`); reads back via `read_open_memory_seek`.
- **Dependencies:** 7zip writer/reader support; Windows platform (`_WIN32` and not `__CYGWIN__`).
- **Integration role:** Guards Unicode correctness in Windows-specific path/symlink serialization.
- **Risks:** Skipped on non-Windows, so regressions can hide outside Windows CI.
- **Study notes:** Test expects read order differences in 7zip output and validates by semantic content, not write order.

## `sources/base-system/libarchive/libarchive/test/test_acl_nfs4.c`
- **Purpose:** System-independent validation of NFSv4 ACL storage/iteration rules in `archive_entry`.
- **Important symbols/configuration:** ACL fixtures `acls1`, `acls2`, `acls_bad`; checks `archive_entry_acl_types`, `archive_entry_acl_reset`, `archive_entry_acl_add_entry`.
- **Dependencies:** Harness helpers `assertEntrySetAcls`, `assertEntryCompareAcls`.
- **Integration role:** Ensures NFS4 semantics and rejection of POSIX/invalid mixed entries.
- **Risks:** Count-based assertions tightly couple to current ACL internal normalization behavior.
- **Study notes:** Covers allow/deny/audit/alarm permutations and many permission/qualifier combinations.

## `sources/base-system/libarchive/libarchive/test/test_acl_nfs4_null_id_overflow.c`
- **Purpose:** Regression test for NFSv4 ACL text serialization overflow/missing-ID issues when name is `NULL` and qualifier is numeric.
- **Important symbols/configuration:** `test_acl_nfs4_null_id_overflow` and `_w`; expects `"9999999"` to appear in narrow and wide text output.
- **Dependencies:** `archive_entry_acl_to_text` and `_w` serializer paths.
- **Integration role:** Protects against heap overrun and wide-path ID loss bugs in ACL formatting.
- **Risks:** Focused on one edge shape; adjacent boundary values may need separate coverage.
- **Study notes:** Inline comments document prior failure signatures (“Buffer overrun” / ASan overflow).

## `sources/base-system/libarchive/libarchive/test/test_acl_nfs4_text.c`
- **Purpose:** Focused parser/serializer tests for NFSv4 ACL text beyond baseline `test_acl_text.c`.
- **Important symbols/configuration:** Canonical strings (`nfs4_std`, `nfs4_extra_id`, `nfs4_compact`); tests for roundtrip, all four entry types, numeric-ID precedence, overflow handling, malformed input, wide-char path.
- **Dependencies:** `archive_entry_acl_from_text(_w)`, `archive_entry_acl_to_text(_w)`, ACL iteration APIs.
- **Integration role:** Hardens text I/O edge cases and warning semantics (`ARCHIVE_WARN` with partial retention).
- **Risks:** String-equality assertions are format-sensitive and can fail on legitimate formatting changes.
- **Study notes:** Explicitly documents `isint()` boundaries (`INT_MAX` rejected, `INT_MAX-1` accepted here).

## `sources/base-system/libarchive/libarchive/test/test_acl_pax.c`
- **Purpose:** Validates ACL preservation through pax archive write/read for POSIX.1e and NFS4 ACLs.
- **Important symbols/configuration:** Large ACL fixtures `acls0..acls5`; writes to memory buffer; compares against shipped reference tar fixtures; reads back and verifies ACL/mode expectations.
- **Dependencies:** pax format writer/reader; fixture helpers `extract_reference_file`, `slurpfile`.
- **Integration role:** End-to-end interoperability/regression anchor for ACL-in-pax encoding.
- **Risks:** Byte-for-byte fixture comparisons are strict and may break on benign metadata/ordering changes.
- **Study notes:** Emits `testout` for manual diff when mismatch occurs.

## `sources/base-system/libarchive/libarchive/test/test_acl_pax_nfs4.tar.uu`
- **Purpose:** Uuencoded reference pax tar fixture for NFS4 ACL regression comparison.
- **Important symbols/configuration:** `begin 644 ...` uuencoding payload.
- **Dependencies:** Decoded at test time by harness reference extraction.
- **Integration role:** Golden file for `test_acl_pax_nfs4`.
- **Risks:** Opaque binary text in VCS; manual review is difficult without decoding.
- **Study notes:** Treat as immutable fixture unless intentionally rebaselining archive bytes.

## `sources/base-system/libarchive/libarchive/test/test_acl_pax_posix1e.tar.uu`
- **Purpose:** Uuencoded reference pax tar fixture for POSIX.1e ACL regression comparison.
- **Important symbols/configuration:** `begin 644 ...` uuencoding payload.
- **Dependencies:** Harness extraction/decoding utilities.
- **Integration role:** Golden file for `test_acl_pax_posix1e`.
- **Risks:** Same fixture-maintenance opacity as other uuencoded assets.
- **Study notes:** Used for exact-output verification, not just semantic ACL parity.

## `sources/base-system/libarchive/libarchive/test/test_acl_platform_nfs4.c`
- **Purpose:** Platform-specific restore/read validation of NFS4 ACLs on real filesystems.
- **Important symbols/configuration:** Extensive portability branches (`ARCHIVE_ACL_SUNOS_NFS4`, `ARCHIVE_ACL_DARWIN`, `ARCHIVE_ACL_LIBRICHACL`, FreeBSD path); mapping helpers `acl_permset_to_bitmap`, `acl_flagset_to_bitmap`; matcher/comparator routines for system ACL objects and `archive_entry`.
- **Dependencies:** System ACL APIs (`sys/acl.h`, richacl, Solaris ACE APIs, Darwin membership APIs), `archive_write_disk`, `archive_read_disk`.
- **Integration role:** Confirms libarchive’s portable ACL model round-trips through OS-native ACL representations.
- **Risks:** Highly environment-sensitive; permission/inheritance semantics vary by platform and filesystem capabilities.
- **Study notes:** Includes preflight writability check (`setTestAcl("pretest")`) and conditional skips.

## `sources/base-system/libarchive/libarchive/test/test_acl_platform_posix1e.c`
- **Purpose:** Platform-specific restore/read tests for POSIX.1e ACLs.
- **Important symbols/configuration:** Fixture `acls2`; ACL permission extraction/match helpers for Solaris vs libacl/FreeBSD; two tests `..._restore` and `..._read`.
- **Dependencies:** System ACL APIs and filesystem ACL support; `archive_write_disk` and `archive_read_disk`.
- **Integration role:** Verifies on-disk ACL application and directory traversal ACL reading correctness (including issue #777 scenario).
- **Risks:** Filesystem/OS variability causes skip-heavy behavior; expected text format differs by platform flags.
- **Study notes:** `..._read` manually constructs files/dirs with distinct ACLs to catch traversal/context bugs.

## `sources/base-system/libarchive/libarchive/test/test_acl_posix1e.c`
- **Purpose:** System-independent correctness tests for POSIX.1e ACL behavior in `archive_entry`.
- **Important symbols/configuration:** Fixtures `acls0/1/2` and invalid `acls_nfs4`; checks mode-bit synthesis, ACL type masks, entry counts, and rejection of NFS4 constructs.
- **Dependencies:** `archive_entry_acl_*` APIs + harness ACL helpers.
- **Integration role:** Baseline logical contract for POSIX ACL handling independent of OS ACL support.
- **Risks:** Relies on implementation detail that trivial ACLs fold into mode bits.
- **Study notes:** Comment notes this trivial-ACL folding behavior is legacy and potentially removable.

## `sources/base-system/libarchive/libarchive/test/test_acl_posix1e_text.c`
- **Purpose:** Focused POSIX.1e text parse/serialize edge-case suite.
- **Important symbols/configuration:** Canonical text fixtures (`posix1e_access/full/extra_id/solaris`), helper `skip_base_entries`; tests cover Solaris mask/other syntax, uppercase mode chars, numeric-ID/overflow boundaries, malformed input, wide path.
- **Dependencies:** `archive_entry_acl_from_text(_w)` and `archive_entry_acl_to_text(_w)`.
- **Integration role:** Extends older ACL text tests with corner cases and overflow/error-path verification.
- **Risks:** Sensitive to exact text formatting; base-entry synthesis assumptions are explicit and brittle.
- **Study notes:** Documents that reset count includes 3 synthesized base entries for ACCESS ACLs.

## `sources/base-system/libarchive/libarchive/test/test_acl_text.c`
- **Purpose:** Broad ACL text conversion tests (POSIX.1e + NFS4, narrow + wide).
- **Important symbols/configuration:** ACL fixtures `acls0/acls1`, expected output corpus `acltext[]`, helpers `convert_s_to_ws`, `compare_acl_text`; tests `test_acl_from_text`, `test_acl_to_text`.
- **Dependencies:** ACL text parse/format APIs and harness ACL comparators.
- **Integration role:** Primary baseline for ACL textual representation modes (`EXTRA_ID`, compact, default markers, separators).
- **Risks:** Large snapshot-style string expectations may need coordinated updates when formatter rules evolve.
- **Study notes:** Includes regression for malformed `default` prefix null-deref path (issue #2744).

## `sources/base-system/libarchive/libarchive/test/test_ar_mode.c`
- **Purpose:** Regression/sanity check for parsed mode bits in ar format entries.
- **Important symbols/configuration:** Inline minimal ar archive `data[]`; asserts resulting mode is `S_IFREG | 0644`.
- **Dependencies:** ar reader via `archive_read_support_format_all`.
- **Integration role:** Guards mode parsing in `ar` header handling.
- **Risks:** Tiny fixture only exercises one mode/value case.
- **Study notes:** Good candidate to expand if more `ar` metadata regressions appear.

## `sources/base-system/libarchive/libarchive/test/test_archive_api_feature.c`
- **Purpose:** Verifies libarchive version-number/string API consistency.
- **Important symbols/configuration:** `ARCHIVE_VERSION_NUMBER`, `archive_version_number()`, `archive_version_string()`, handling of optional suffix (`dev` or single-letter stage).
- **Dependencies:** Public version APIs.
- **Integration role:** Ensures compile-time/runtime version metadata agree.
- **Risks:** Assumes specific suffix conventions.
- **Study notes:** Useful smoke check for release packaging/version stamping.

## `sources/base-system/libarchive/libarchive/test/test_archive_clear_error.c`
- **Purpose:** Tests error state set/clear behavior on archive objects.
- **Important symbols/configuration:** `archive_set_error`, `archive_errno`, `archive_error_string`, `archive_clear_error`.
- **Dependencies:** archive error API on a `archive_read_new()` object.
- **Integration role:** Confirms callers can reliably reset error state.
- **Risks:** Narrow behavioral scope; does not test thread/concurrency contexts.
- **Study notes:** Simple API contract test with explicit NULL error-string expectation after clear.

## `sources/base-system/libarchive/libarchive/test/test_archive_cmdline.c`
- **Purpose:** Tests internal command-line parser used by external filter command handling.
- **Important symbols/configuration:** Includes private header with `__LIBARCHIVE_TEST`; exercises `__archive_cmdline_allocate/parse/free`; checks `path`, `argv`, `argc` under quoting/spacing/path cases.
- **Dependencies:** Internal API `archive_cmdline_private.h`.
- **Integration role:** Protects shell-like tokenization behavior relied upon by filter program execution paths.
- **Risks:** Parsing semantics are subtle; platform shell expectation mismatches can occur if behavior changes.
- **Study notes:** Cases include embedded quotes and trailing spaces, not just standard arg splitting.

## `sources/base-system/libarchive/libarchive/test/test_archive_digest.c`
- **Purpose:** Sanity tests for internal digest wrappers (MD5, RMD160, SHA1/256/384/512).
- **Important symbols/configuration:** Uses private `archive_digest_private.h`; each test hashes empty buffer and compares fixed expected digest bytes.
- **Dependencies:** Platform crypto backend availability; returns skip if algo unsupported.
- **Integration role:** Validates algorithm plumbing and consistent digest outputs.
- **Risks:** Only empty-input vectors; doesn’t exercise incremental chunk edge patterns beyond trivial update.
- **Study notes:** Good canary for backend linkage/configuration regressions.

## `sources/base-system/libarchive/libarchive/test/test_archive_match_owner.c`
- **Purpose:** Tests owner-based inclusion filters in archive_match (uid/gid/uname/gname, narrow/wide).
- **Important symbols/configuration:** Helper subtests `test_uid`, `test_gid`, `test_uname_*`, `test_gname_*`; APIs `archive_match_include_*` + `archive_match_owner_excluded`.
- **Dependencies:** `archive_match` and `archive_entry` APIs.
- **Integration role:** Ensures ownership filters integrate correctly with global `archive_match_excluded`.
- **Risks:** Literal name/id fixtures are simple; no locale/case-folding edge coverage.
- **Study notes:** Consistently validates both specific owner predicate and combined exclusion predicate.

## `sources/base-system/libarchive/libarchive/test/test_archive_match_path.c`
- **Purpose:** Tests path include/exclude pattern engine, file-loaded patterns, wide/narrow variants, and unmatched-inclusion reporting.
- **Important symbols/configuration:** Helpers for exclusion/inclusion paths; APIs `archive_match_{exclude,include}_pattern(_w)`, `_from_file(_w)`, `archive_match_path_unmatched_inclusions_next(_w)`.
- **Dependencies:** Temporary fixture files (`exclusion`, `inclusion`, null-separated variants) created at runtime.
- **Integration role:** Validates matching semantics and state tracking used by selective extraction/listing flows.
- **Risks:** Regex/glob interpretation expectations (`^aa*`, `aa*`) are behavior-sensitive.
- **Study notes:** Includes mixed include+exclude precedence scenario and unmatched pattern introspection.

