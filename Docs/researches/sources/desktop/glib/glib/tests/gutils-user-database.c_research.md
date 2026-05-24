# Research: sources/desktop/glib/glib/tests/gutils-user-database.c

Source group: `group-009882-52ea72c927e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/tests/gdatetime.c`
- **Purpose**: Comprehensive GLib test suite for `GDateTime`/`GTimeZone`, covering constructors, parsing, formatting, arithmetic, DST behavior, timezone parsing/caching, locale/era behavior, overflow handling, and regression cases.
- **Important symbols/config**
  - Assertion helpers: `ASSERT_DATE`, `ASSERT_TIME`.
  - Environment guards: `skip_if_running_uninstalled()`, unsets `LANGUAGE`/`CHARSET` in `main()`.
  - Platform branches: `G_OS_UNIX`, `G_OS_WIN32`, `HAVE_UNSHARE`, `HAVE_LANGINFO_ERA`.
  - Private API touchpoint: `_g_era_description_parse()` via `gdatetime-private.h`.
  - Massive test registration via `g_test_add_func()` and fixture-based `g_test_add()` for `/GTimeZone/unix_localtime/*`.
- **Dependencies**
  - GLib core test framework and date/time APIs.
  - C runtime time/locale (`time.h`, `setlocale`), gettext (`bind_textdomain_codeset`), platform APIs (Win32 locale/timezone; Linux `unshare()/chroot()`).
  - Bundled timezone fixtures from `G_TEST_DIST/time-zones/*`.
- **Integration role**
  - Acts as a key correctness/regression gate for date/time behavior across locales, encodings, DST transitions, ISO8601 parsing, and POSIX/RFC8536 timezone parsing.
  - Encodes historical bug repros (`g_test_bug(...)`) to prevent regressions.
- **Risks**
  - **Flaky/environment-sensitive**: locale availability (`ja_JP`, `th_TH`, `fa_IR`, etc.), installed translations, system tzdata variants, and platform differences can cause skips or behavior drift.
  - **Long runtime**: `test_all_dates()` iterates years `1..9999` day-by-day.
  - **Private API coupling**: tests for `_g_era_description_parse()` depend on internal format stability.
- **Study notes**
  - Distinguish intentionally unsupported ISO8601 forms from supported ones.
  - Pay attention to DST ambiguity/nonexistent times (`find_interval`, `adjust_time`).
  - Locale tests intentionally validate Unicode/non-UTF8 edge paths and modifier semantics (`%E`, `%O`, `%:z` variants).

---

### `sources/desktop/glib/glib/tests/gen-casefold-txt.py`
- **Purpose**: Generates casefolding test vectors from Unicode `CaseFolding.txt`.
- **Important symbols/config**
  - CLI args: `UNICODE-VERSION`, `CaseFolding.txt`.
  - Field indexes: `CODE`, `STATUS`, `MAPPING`.
  - Skips statuses in `"ST"` (simple/Turkic mappings), emits remaining mappings plus handcrafted seed test.
- **Dependencies**
  - Python stdlib (`argparse`, `sys`), Unicode data file format.
- **Integration role**
  - Produces deterministic fixture text consumed by GLib Unicode casefold tests.
- **Risks**
  - Assumes specific Unicode file schema (`;`-separated, expected field count).
  - `status in "ST"` is concise but implicit; relies on one-char status values.
- **Study notes**
  - Output is plain tab-separated source→expected mappings; generated header embeds Unicode version for traceability.

---

### `sources/desktop/glib/glib/tests/gen-casemap-txt.py`
- **Purpose**: Builds case-mapping test corpus (lower/title/upper) from `UnicodeData.txt` and `SpecialCasing.txt`.
- **Important symbols/config**
  - CLI args: `UNICODE-VERSION`, `UnicodeData.txt`, `SpecialCasing.txt`.
  - Core maps: `upper`, `title`, `lower`.
  - Handles UnicodeData gaps/ranges (`<... Last>`), and overrides from unconditional `SpecialCasing`.
  - Ignores conditional special casing in data file, but injects extensive handcrafted locale-sensitive vectors (Turkish, Lithuanian, Greek sigma, etc.).
- **Dependencies**
  - Python stdlib, Unicode data formats.
- **Integration role**
  - Generates high-coverage test fixtures for GLib string case conversion behavior, including locale-sensitive edge cases.
- **Risks**
  - Potentially heavy output (iterates up to `0x10FFFF`).
  - Conditional casing logic is deliberately not auto-imported; correctness depends on curated manual vectors.
- **Study notes**
  - Useful reference for what GLib expects from locale-aware casing beyond raw Unicode tables.

---

### `sources/desktop/glib/glib/tests/getpwuid-preload.c`
- **Purpose**: LD_PRELOAD/DYLD interposer to corrupt passwd results (`pw_name = NULL`) during tests, validating robustness of GLib user-info utilities.
- **Important symbols/config**
  - Wrapper macros: `GET_REAL`, `DEFINE_WRAPPER`; Linux/ELF vs macOS interpose strategy.
  - `should_modify_result()` gates behavior to active GLib tests (`g_test_get_path()` non-empty).
  - Wrapped funcs: `getpwuid`, optional `getpwnam_r`, `getpwuid_r`.
- **Dependencies**
  - Dynamic linker interfaces (`dlsym`, dyld interpose), libc passwd APIs, GLib test API.
- **Integration role**
  - Fault-injection helper used by user-database tests to ensure null-field handling paths don’t crash.
- **Risks**
  - Global process-wide interposition can affect wrapper/harness processes; mitigated by `should_modify_result()`.
  - `getpwuid` wrapper dereferences returned pointer (`my_pw = *pw`) without local null-check; assumes real libc call succeeded in test conditions.
- **Study notes**
  - This is intentionally hostile test plumbing, not production logic.

---

### `sources/desktop/glib/glib/tests/gpoll.c`
- **Purpose**: Windows-specific stress/perf/correctness test for `g_poll()` with many socket event handles plus Win32 message queue integration.
- **Important symbols/config**
  - Scale constants: `NUM_POLLEES=999`, `NUM_POLLFDS=1000`.
  - Uses `G_WIN32_MSG_HANDLE` in final pollfd slot.
  - Timing histogram utilities: `bucketize()`, `print_buckets()`.
  - Scenarios: empty poll, single active socket, half/all active sockets, with/without posted `WM_APP`.
- **Dependencies**
  - Winsock2 (`WSA*`, sockets), Win32 messaging (`PostMessage`, `PeekMessage`), GLib polling APIs.
- **Integration role**
  - Validates Win32 backend semantics of `g_poll()` under high descriptor count and mixed I/O/message events.
- **Risks**
  - Timing output labels say `ns`, but `g_get_monotonic_time()` is microseconds; metric labeling/averaging (`/ NUM_POLLEES` vs `/ REPEAT`) appears benchmark-oriented and not statistically rigorous.
  - `REPEAT` is `1`, so performance distribution data is minimal by default.
  - Heavy resource use may be sensitive on constrained CI.
- **Study notes**
  - Key correctness checks are event counts (`r`) and message/socket readiness synchronization, not benchmark precision.

---

### `sources/desktop/glib/glib/tests/gutils-user-database.c`
- **Purpose**: Verifies GLib user-name/real-name fallbacks when passwd data is malformed (with preload injector).
- **Important symbols/config**
  - Test: `test_get_user_database_entry()`.
  - Assertions expect `g_get_user_name() == "somebody"` and `g_get_real_name() == "Unknown"`.
- **Dependencies**
  - GLib user utility APIs; relies on external preload helper (`getpwuid-preload.c`) configured by harness.
- **Integration role**
  - End-to-end regression check for defensive behavior in `g_get_user_database_entry()` call chain.
- **Risks**
  - Strong dependence on harness setup/environment; without preload injection expectations may differ.
- **Study notes**
  - Small test by design; real fault mechanics are in preload interposer.

---

### `sources/desktop/glib/glib/tests/guuid.c`
- **Purpose**: Basic validation tests for UUID parsing and random UUID generation APIs.
- **Important symbols/config**
  - `test_guuid_string()`: accepts canonical 36-char hyphenated UUIDs; rejects malformed forms (missing groups, non-hex, URN/braced forms).
  - `test_guuid_random()`: checks format validity, length, and non-equality across two generated UUIDs.
- **Dependencies**
  - GLib UUID APIs (`g_uuid_string_is_valid`, `g_uuid_string_random`), GLib test framework.
- **Integration role**
  - Sanity gate for UUID utility behavior and output shape.
- **Risks**
  - Randomness test only checks two samples and inequality; not a statistical entropy test.
- **Study notes**
  - Clarifies API contract: validator expects strict canonical string form, not URN wrappers.

