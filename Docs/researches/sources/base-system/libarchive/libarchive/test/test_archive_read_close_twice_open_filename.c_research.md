# Research: sources/base-system/libarchive/libarchive/test/test_archive_read_close_twice_open_filename.c

Source group: `group-003643-cadc7eee1b67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_match_time.c`
- **Purpose:** Comprehensive behavior test for `archive_match` time filters over `mtime`/`ctime` using direct timestamps, date strings, and file-derived timestamps.
- **Important symbols/config:** `ARCHIVE_MATCH_MTIME`, `ARCHIVE_MATCH_CTIME`, `ARCHIVE_MATCH_NEWER`, `ARCHIVE_MATCH_OLDER`, `ARCHIVE_MATCH_EQUAL`; APIs `archive_match_include_time/date/date_w/file_time/file_time_w`, `archive_match_exclude_entry`, `archive_match_time_excluded`.
- **Dependencies:** `archive_match`, `archive_entry`, `archive_read_disk_entry_from_file`, `archive_parse_date`, filesystem helpers (`assertMakeFile`, `assertUtimes`, `sleepUntilAfter`, `stat`).
- **Integration role:** Validates selection/exclusion logic used by `bsdtar`-style include/exclude-by-time features, including path-specific rules and MBS/WCS interfaces.
- **Risks/study notes:** `ctime` tests are skipped on Windows; boundary checks at second/nanosecond edges are central; test relies on synthetic file timestamp ordering and platform timestamp behavior.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_parse_date.c`
- **Purpose:** Verifies `archive_parse_date()` across absolute dates, relative expressions, time zones, ctime format, Unix `@epoch` syntax, and overflow handling.
- **Important symbols/config:** `archive_parse_date`, `time_t` width branch (`sizeof(time_t) <= 4 ? -1 : ...`), fixed reference times for DST-stable assertions.
- **Dependencies:** libc time handling only (`time(NULL)`), test harness assertions.
- **Integration role:** Guards parser correctness for all features that accept user-entered date expressions.
- **Risks/study notes:** Locale/timezone sensitivity is mitigated via UTC and fixed baselines; explicit invalid-input assertions document expected failure contract (`-1`).

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_pathmatch.c`
- **Purpose:** Exhaustive spec/regression test for wildcard path matching semantics (`*`, `?`, classes, escaping, normalization, anchors).
- **Important symbols/config:** `archive_pathmatch`, `archive_pathmatch_w`, flags `PATHMATCH_NO_ANCHOR_START/END`; checks `.`/`..`/slash normalization and literal `^`/`$` behavior.
- **Dependencies:** internal matcher header via `#define __LIBARCHIVE_TEST` + `"archive_pathmatch.h"`.
- **Integration role:** Defines expected matching behavior for include/exclude pattern features in archive tools.
- **Risks/study notes:** Semantics intentionally differ from many shell globs (`*`/`?` match `/`); tests encode corner-case policy decisions (e.g., malformed bracket forms).

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_pathmatch_oob.c`
- **Purpose:** Security regression harness for prior OOB-read bugs in path matching (`BUG-003`, `BUG-007`).
- **Important symbols/config:** Direct call to internal `__archive_pathmatch`; `replay_pathmatch_repro()` reconstructs fuzz inputs with tight heap buffers to trigger ASan on overread.
- **Dependencies:** `extract_reference_file`, stdio/stdlib/string, binary repro artifacts.
- **Integration role:** Prevents reintroduction of memory-safety issues in matcher internals under malformed patterns.
- **Risks/study notes:** Test value is highest under ASan/fuzz-style builds; split-point fallback logic (`split==0`) means malformed corpus still gets exercised.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_pathmatch_oob_bracket.bin.uu`
- **Purpose:** Uuencoded fuzz repro payload for bracket-expression OOB regression.
- **Important symbols/config:** Encoded `test_archive_pathmatch_oob_bracket.bin`, consumed by `extract_reference_file`.
- **Dependencies:** Test harness file extraction/decoding path.
- **Integration role:** Replays exact crashing/minimized input against fixed matcher.
- **Risks/study notes:** Binary fixture integrity is critical; accidental re-encoding changes can silently reduce coverage.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_pathmatch_oob_strchr.bin.uu`
- **Purpose:** Uuencoded fuzz repro payload for `strchr`-related OOB regression path.
- **Important symbols/config:** Encoded `test_archive_pathmatch_oob_strchr.bin`.
- **Dependencies:** Same extraction pipeline as other reference binaries.
- **Integration role:** Corpus-locked regression input for memory-safety validation.
- **Risks/study notes:** Large malformed input shape likely exercises deep parser paths; keep artifact byte-identical.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read.c`
- **Purpose:** Validates internal read-ahead behavior at EOF boundary.
- **Important symbols/config:** Internal `__archive_read_ahead` from `archive_read_private.h`; checks repeated oversized reads return `NULL` while preserving `avail`.
- **Dependencies:** Raw in-memory reader (`archive_read_open_memory`, `archive_read_support_format_raw`).
- **Integration role:** Protects low-level buffering contract used by format readers.
- **Risks/study notes:** Uses internal API, so refactors in buffer management can break subtle invariants.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_add_passphrase.c`
- **Purpose:** Exercises passphrase registration and retrieval order, including callback interaction.
- **Important symbols/config:** `archive_read_add_passphrase`, `archive_read_set_passphrase_callback`, internal `__archive_read_reset_passphrase` / `__archive_read_next_passphrase`.
- **Dependencies:** `archive_read` object internals; callback state via `client_data`.
- **Integration role:** Ensures encrypted archive readers get deterministic passphrase iteration semantics.
- **Risks/study notes:** Sequence/reset behavior is nuanced; tests explicitly capture “no reset” case and mixed static+callback precedence.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_close_twice.c`
- **Purpose:** Confirms `archive_read_close()` is idempotent on unopened reader.
- **Important symbols/config:** repeated `archive_read_close`, expected zero `archive_errno`, null error string.
- **Dependencies:** base read handle lifecycle.
- **Integration role:** Hardens API safety for double-close cleanup paths.
- **Risks/study notes:** Small but important for robust caller error handling.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_close_twice_open_fd.c`
- **Purpose:** Verifies idempotent close after `archive_read_open_fd`.
- **Important symbols/config:** `archive_read_support_format_empty`, `archive_read_open_fd(a, 0, 0)` then double close.
- **Dependencies:** stdin fd `0` availability in test environment.
- **Integration role:** Ensures open/close state transitions are safe for fd-based sources.
- **Risks/study notes:** Environment-dependent if fd `0` is unusual, but assertion contract is clear.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_close_twice_open_filename.c`
- **Purpose:** Same idempotent close validation for filename-based open path.
- **Important symbols/config:** `assertMakeFile`, `archive_read_open_filename`, repeated `archive_read_close`.
- **Dependencies:** filesystem creation.
- **Integration role:** Confirms consistent close behavior across source backends.
- **Risks/study notes:** Minimal functional risk; mostly lifecycle regression coverage.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_multiple_data_objects.c`
- **Purpose:** Tests multi-part archive reading (split RAR) via built-in multi-filename and custom callback data-object switching.
- **Important symbols/config:** `archive_read_open_filenames`, `archive_read_append_callback_data`, callback set (`open/read/skip/close/switch/seek`), `archive_file_count`.
- **Dependencies:** reference split RAR parts, platform fd wrappers (`_open/_read/_lseek` on Windows).
- **Integration role:** Validates archive reader can span multiple physical objects and still deliver coherent entry stream.
- **Risks/study notes:** Large-file loop tests sustained read correctness; callback path is a high-risk integration surface (resource ownership/switch semantics).

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_next_header_empty.c`
- **Purpose:** Distinguishes behavior on empty input between raw, empty, and tar format handlers.
- **Important symbols/config:** `archive_read_support_format_raw/empty/tar`, `ARCHIVE_FATAL` for raw-only empty file, `ARCHIVE_EOF` for empty/tar handlers.
- **Dependencies:** temporary files `emptyfile`, `empty.tar` (512 null bytes).
- **Integration role:** Documents format negotiation and EOF semantics for degenerate archives.
- **Risks/study notes:** Important for UX consistency: empty input may be “fatal” or “valid empty archive” depending on enabled formats.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_next_header_raw.c`
- **Purpose:** Verifies raw format produces one synthetic header then EOF, with and without explicit `archive_read_data_skip`.
- **Important symbols/config:** constant `DATA`, `archive_read_open_memory`, `archive_read_next_header`, optional `archive_read_data_skip`.
- **Dependencies:** raw format reader only.
- **Integration role:** Baseline contract for raw-reader consumers and skip behavior.
- **Risks/study notes:** Ensures callers need not always manually skip data before next header.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_open2.c`
- **Purpose:** Matrix test for `archive_read_open2()` callback requirements and error messaging.
- **Important symbols/config:** callback set permutations; expected strings `"No reader function provided..."` and `"No formats registered"`.
- **Dependencies:** custom trivial callbacks, optional format registration.
- **Integration role:** Defines strict API preconditions for custom I/O open path.
- **Risks/study notes:** Error string assertions are brittle to message text changes but enforce user-facing diagnostics.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_set_filter_option.c`
- **Purpose:** Validates `archive_read_set_filter_option` return codes on empty/unknown options with and without filters loaded.
- **Important symbols/config:** macro `should(...)`; unknown module/option cases should fail.
- **Dependencies:** optional `archive_read_support_filter_all`.
- **Integration role:** Guards option-routing behavior for filter-specific config.
- **Risks/study notes:** Mostly negative tests; does not verify specific known filter options here.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_set_format_option.c`
- **Purpose:** Tests format-option setter behavior, especially known `iso9660:joliet` option under pristine vs loaded formats.
- **Important symbols/config:** `known_option_rv = pristine ? ARCHIVE_FAILED : ARCHIVE_OK`.
- **Dependencies:** `archive_read_support_format_all` when non-pristine.
- **Integration role:** Confirms format options are rejected until relevant format modules are registered.
- **Risks/study notes:** Encodes subtle “known-but-unavailable” vs “unknown” distinction.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_set_option.c`
- **Purpose:** Similar matrix for generic `archive_read_set_option` (format+filter combined API).
- **Important symbols/config:** same unknown/known option patterns as format-specific test; both filter/format stacks initialized in non-pristine mode.
- **Dependencies:** `archive_read_support_filter_all`, `archive_read_support_format_all`.
- **Integration role:** Ensures umbrella option API mirrors module-specific behavior.
- **Risks/study notes:** Duplication is intentional cross-API consistency check.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_set_options.c`
- **Purpose:** Parser/semantics test for comma-separated bulk options string API.
- **Important symbols/config:** inputs like `"fubar:snafu"`, `"joliet"`, `"!joliet"`, `",joliet"`, `"joliet,snafu"`; asserts both return codes and error-string precedence.
- **Dependencies:** option parser in read API; pristine vs initialized state.
- **Integration role:** Validates config UX and deterministic diagnostics for batch option parsing.
- **Risks/study notes:** Error precedence changes can break expectations; useful for CLI `--options` compatibility.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_read_support.c`
- **Purpose:** Ensures `archive_read_support_*` and format-by-code/set-format APIs behave correctly on valid vs invalid archive handle types.
- **Important symbols/config:** helpers `test_success`, `test_failure`, `test_filter_or_format`; exhaustive `format_codes[]` coverage.
- **Dependencies:** all constructor/destructor families (`archive_read_new`, `archive_write_new`, `archive_read_disk_new`, `archive_write_disk_new`).
- **Integration role:** Enforces API type safety and consistent fatal error behavior.
- **Risks/study notes:** Broad compatibility net; warns may appear (`ARCHIVE_WARN`) and are explicitly handled.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_set_error.c`
- **Purpose:** Verifies `archive_set_error` sets error code/string exactly.
- **Important symbols/config:** helper `test(a, code, msg)`; note about `%s` with `NULL` causing segfault, intentionally not tested.
- **Dependencies:** generic archive error state APIs.
- **Integration role:** Basic invariant for error propagation throughout libarchive.
- **Risks/study notes:** Documents unsafe usage pattern (`"%s", NULL`) still present.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_string.c`
- **Purpose:** Unit tests for `archive_string` primitives and utility sorting.
- **Important symbols/config:** extent growth constant `EXTENT=32`; operations `archive_string_ensure/strcat/strncat/strncpy/strcpy/concat/copy/sprintf/dirname`; `archive_utility_string_sort`.
- **Dependencies:** internal header `"archive_string.h"` under `__LIBARCHIVE_TEST`; libc `rand`, `time`, heap allocation.
- **Integration role:** Protects core string container behavior used pervasively across path/metadata logic.
- **Risks/study notes:** Buffer length/length invariants are critical; random shuffle in sort test is nondeterministic order generation but deterministic expected final sort.

### FILE: `sources/base-system/libarchive/libarchive/test/test_archive_string_conversion.c`
- **Purpose:** Large cross-encoding/normalization suite for UTF-8/UTF-16/WCS conversions, locale interactions, and `archive_mstring` behavior.
- **Important symbols/config:** normalization options `SCONV_SET_OPT_NORMALIZATION_C/D`; helpers for Unicode codepoint encoding; tests for NFC/NFD, Mac-specific non-decomposed exceptions, charset canonicalization, conversion failures in `C`/Latin-1 locales, and Windows-specific UTF conversions.
- **Dependencies:** locales (`en_US.UTF-8`, `en_US.ISO8859-1`, `ru_RU.KOI8-R` / Windows equivalents), reference compressed file `test_archive_string_conversion.txt.Z`, string-conversion APIs, `archive_write_set_options("hdrcharset=UTF-8")`.
- **Integration role:** Critical for correct filename/comment encoding handling across platforms and archive formats.
- **Risks/study notes:** Highly environment-dependent (locale availability, platform wchar semantics); many branches intentionally skip when prerequisites missing, so CI coverage can vary by OS/locale setup.

