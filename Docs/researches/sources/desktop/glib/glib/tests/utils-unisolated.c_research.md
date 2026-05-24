# Research: sources/desktop/glib/glib/tests/utils-unisolated.c

Source group: `group-009890-473dab993a69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/tests/unicode.c`
- **Purpose:** Large conformance/regression suite for GLib Unicode APIs (`g_unichar_*`, `g_utf8_*`, normalization, script tags, composition/decomposition, locale-sensitive casing).
- **Key symbols/config:** `save_and_clear_env()`, many `test_*` functions, data-driven tables for script/break/type/class mappings, locale switching (`setlocale`, Win32 `SetThreadLocale`), test-data files `casemap.txt` and `casefold.txt`.
- **Dependencies:** GLib core/test APIs, `glib/gunidecomp.h`, C locale APIs, optional Win32 locale APIs.
- **Integration role:** Protects Unicode database integration and generated lookup tables; validates edge behavior at table boundaries (`G_UNICODE_LAST_CHAR`, etc.) and platform-locale interactions.
- **Risks:** Locale-dependent tests can skip/fail if locales unavailable; broad hard-coded Unicode expectations need updates when Unicode tables/versions change; boundary tests may become brittle around internal table constants.
- **Study notes:** Good map of GLib Unicode surface area; `test_casemap_and_casefold()` and `test_iso15924()` are especially useful for understanding external data contract expectations.

## `sources/desktop/glib/glib/tests/unix.c`
- **Purpose:** Tests GLib Unix-specific APIs: fd lifecycle (`g_closefrom`, `g_fdwalk_set_cloexec`), pipes (`g_unix_open_pipe`, `GUnixPipe`), signal sources, passwd lookup, child-watch behavior, fd→path lookup.
- **Key symbols/config:** `test_closefrom*`, `test_pipe*`, `test_signal*`, `test_child_wait`, `test_fd_query_path*`; subprocess trapping via `g_test_trap_subprocess()`.
- **Dependencies:** `glib-unix.h`, POSIX (`fcntl`, `fork`, `waitpid`, `sigaction`, `sigaltstack`, `kill`, `unistd`), GLib main loop.
- **Integration role:** Verifies GLib wrappers preserve Unix semantics and error mapping while integrating with GLib event loop.
- **Risks:** Timing/randomness in `test_child_wait` can be flaky on slow CI; signal/alt-stack behavior differs across kernels/libcs/valgrind; tests are inherently Unix/platform-sensitive.
- **Study notes:** Strong reference for expected interactions between GLib main-context signal delivery and raw POSIX signal state.

## `sources/desktop/glib/glib/tests/uri.c`
- **Purpose:** Comprehensive URI parsing/building/normalization/parameter/file-URI conversion tests for legacy and modern `GUri` APIs.
- **Key symbols/config:** `file_to_uri_tests`, `file_from_uri_tests`, `absolute_tests`, `relative_tests`, `normalize_*_tests`, `params_tests`; extensive use of `GUriFlags` and `GUriParamsFlags`.
- **Dependencies:** GLib URI APIs (`g_uri_parse`, `g_uri_split*`, `g_uri_join*`, `g_uri_parse_params`, etc.), platform branches (`G_OS_WIN32`) for filename semantics.
- **Integration role:** Regression net for RFC 3986 behavior plus GLib-specific relaxed parsing and normalization rules; validates consistent round-trips and error domains/codes.
- **Risks:** Very large expectation matrix is maintenance-heavy; platform divergence (Windows vs Unix paths/hostnames) complicates updates; subtle flag combinations can mask behavior changes.
- **Study notes:** Best single file to learn GLib URI contracts, especially differences between strict and relaxed parsing and scheme-normalization effects.

## `sources/desktop/glib/glib/tests/utf8-misc.c`
- **Purpose:** Focused functional tests for common UTF-8 helpers (`strlen`, `strncpy`, `strrchr`, `reverse`, `substring`, `make_valid`, `truncate_middle`).
- **Key symbols/config:** `truncate_middle_helper()`, explicit byte-sequence cases, multibyte and invalid-input coverage.
- **Dependencies:** GLib UTF-8 utility APIs and test framework.
- **Integration role:** Guards user-facing UTF-8 string utility behavior and edge-case outputs (replacement chars, embedded NUL handling, ellipsis truncation).
- **Risks:** Hard-coded output strings can fail with any intended semantic tweaks; does not deeply fuzz malformed inputs.
- **Study notes:** Quick entry point for practical GLib UTF-8 string API behavior.

## `sources/desktop/glib/glib/tests/utf8-performance.c`
- **Purpose:** Performance benchmark harness for core UTF-8 operations across ASCII/Latin-1/Cyrillic/Han sample texts.
- **Key symbols/config:** `num_iterations` (`g_test_perf()`-dependent), `grind_*` benchmark functions, `perform()`, `add_cases()`.
- **Dependencies:** GLib test timer/perf APIs and UTF-8 conversion/validation routines.
- **Integration role:** Tracks throughput regressions in low-level UTF-8 primitives.
- **Risks:** Microbenchmarks are environment-sensitive (CPU/allocator/cache/noise); results are comparative, not absolute correctness.
- **Study notes:** Useful for identifying hot paths and understanding which UTF-8 APIs allocate (`g_utf8_to_ucs4*`) vs scan-only.

## `sources/desktop/glib/glib/tests/utf8-pointer.c`
- **Purpose:** Validates offset/pointer conversion and forward/backward UTF-8 navigation routines.
- **Key symbols/config:** `test_utf8()`, `test_length()`, `test_find()`, long mixed UTF-8 fixture `longline`, macro-based repeated checks in `test_find`.
- **Dependencies:** GLib UTF-8 pointer APIs (`g_utf8_offset_to_pointer`, `g_utf8_pointer_to_offset`, `g_utf8_find_prev_char`, `g_utf8_find_next_char`).
- **Integration role:** Protects correctness of pointer arithmetic APIs used by text widgets/parsers.
- **Risks:** Includes compiler-optimization caveat (documented GCC/LTO issue), so fragile optimizer interactions are a known concern.
- **Study notes:** Good for understanding exact boundary semantics of `find_next/prev` and embedded-NUL behavior.

## `sources/desktop/glib/glib/tests/utf8-private.c`
- **Purpose:** Tests internal/private UTF-8→UTF-16 conversion helpers that sanitize invalid UTF-8 (`g_utf8_to_utf16_make_valid*`).
- **Key symbols/config:** `test_utf8_to_utf16_make_valid()`, `test_utf8_to_utf16_make_valid_backtrack()`, inclusion of private header `glib/gunicodeprivate.h`.
- **Dependencies:** GLib private Unicode APIs, staging-buffer behavior, replacement-character handling.
- **Integration role:** Verifies internal conversion guarantees used by higher-level components needing robust UTF-16 output despite bad UTF-8 input.
- **Risks:** Private API tests are tightly coupled to internals and may require synchronized changes with implementation refactors.
- **Study notes:** Important for understanding fallback semantics and offset backtracking across variable-width/invalid sequences.

## `sources/desktop/glib/glib/tests/utf8-validate.c`
- **Purpose:** Exhaustive validity test corpus for `g_utf8_validate`, `g_utf8_validate_len`, and `g_utf8_get_char_validated`.
- **Key symbols/config:** Huge `global_test[]` table with expected validity and failure offsets; `UNICODE_VALID` macro; `do_test()` and dedicated `test_utf8_get_char_validated()`.
- **Dependencies:** GLib UTF-8 validator APIs, `strlen` for alternate call-path checks.
- **Integration role:** Core regression suite for malformed/overlong/surrogate/non-Unicode handling and max-length semantics.
- **Risks:** Massive static corpus is hard to evolve; expected offsets must stay exact; behavior differences between length-limited and NUL-terminated modes are subtle and easy to break.
- **Study notes:** Primary reference for GLib’s strictness policy and error-offset contract.

## `sources/desktop/glib/glib/tests/utf8.txt`
- **Purpose:** Externalized UTF-8 test vectors (valid, incomplete, malformed, overlong, not-unicode) derived from Markus Kuhn’s corpus with extra GLib cases.
- **Key symbols/config:** 2–3 line case format (`string`, status, optional UCS-4 sequence); statuses include `VALID`, `INCOMPLETE`, `NOTUNICODE`, `OVERLONG`, `MALFORMED`.
- **Dependencies:** Meant for test consumers/parsers in GLib test suite (not executable itself).
- **Integration role:** Shared canonical data fixture for UTF-8 conformance checks.
- **Risks:** Contains non-printable/problematic sequences; easy to corrupt if edited with tooling that normalizes encoding/newlines.
- **Study notes:** Keep file byte-exact; comments describe parsing contract clearly.

## `sources/desktop/glib/glib/tests/utils-isolated.c`
- **Purpose:** Verifies `G_TEST_OPTION_ISOLATE_DIRS` behavior: GLib directory getters should resolve under isolated temp hierarchy; cleanup behavior tested for failures/symlinks.
- **Key symbols/config:** global `test_tmpdir` from `G_TEST_TMPDIR`; cleanup tests using subprocess mode and permission/symlink scenarios.
- **Dependencies:** GLib test harness, GLib dir APIs, filesystem ops (`g_mkdir_with_parents`, `g_chmod`, symlink on Unix).
- **Integration role:** Ensures test isolation does not leak to real user/system dirs and cleanup is safe/non-destructive.
- **Risks:** Filesystem permission and symlink semantics vary by platform; Windows symlink availability gated.
- **Study notes:** Critical for understanding safety guarantees of isolated test runs.

## `sources/desktop/glib/glib/tests/utils-unisolated.c`
- **Purpose:** Confirms XDG directory resolution from real environment when tests are *not* directory-isolated.
- **Key symbols/config:** `test_xdg_dirs()` checks `XDG_*` env precedence/fallback defaults (`~/.config`, `~/.local/share`, etc.).
- **Dependencies:** GLib directory APIs, Unix env semantics (`G_OS_UNIX` gated).
- **Integration role:** Complements `utils-isolated.c` by asserting baseline non-isolated behavior.
- **Risks:** Environment-dependent; unexpected CI env settings can change expectations if not controlled.
- **Study notes:** Minimal but useful for verifying user-dir derivation logic and fallback rules.

