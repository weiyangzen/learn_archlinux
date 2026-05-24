# Research: sources/base-system/networkmanager/src/libnm-glib-aux/tests/test-shared-general.c

Source group: `group-004040-c6fbad5fdc41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-glib-aux/tests/meson.build`

- **Purpose:** Defines test executables for `libnm-glib-aux` and registers them with Meson test runner.
- **Important symbols/configuration:**
  - Builds `test-shared-general` unconditionally.
  - Builds `test-json-aux` only when `jansson_dep.found()`.
  - Uses shared harness via `test_script` and `test_args + [exe.full_path()]`.
  - Applies `default_test_timeout`.
- **Dependencies:**
  - Common: `glib_dep`, includes `src_inc`/`top_inc`, links `libnm_log_null`, `libnm_glib_aux`, `libnm_std_aux`, `libc_siphash`.
  - JSON test adds `jansson_dep` and `dl_dep`.
- **Integration role:** Connects unit tests to the project’s test matrix and enforces optional-feature gating (JSON wrapper checks only when Jansson is present).
- **Risks:**
  - Optional dependency gating can hide regressions in JSON adapter paths on builders without Jansson.
  - Shared wrapper script (`test_script`) behavior affects both tests.
- **Study notes:** Start here to understand which tests are expected in CI and which are conditional by build environment.

## `sources/base-system/networkmanager/src/libnm-glib-aux/tests/test-json-aux.c`

- **Purpose:** Validates NetworkManager’s JSON abstraction layer (`nm-json-aux`) against Jansson ABI/API expectations.
- **Important symbols/configuration:**
  - `test_jansson()` is the core test.
  - Compile-time ABI checks via `G_STATIC_ASSERT_EXPR` and `_ASSERT_FIELD` for enum/value/struct layout compatibility:
    - `NM_JSON_*` vs `JSON_*`
    - `nm_json_t` vs `json_t`
    - `nm_json_error_t` vs `json_error_t`
  - Runtime vtable checks via `nm_json_vt()` and `CHECK_FCN(...)` macro to ensure NM wrapper function pointers map to Jansson functions.
  - GLib test registration: `g_test_add_func("/general/test_jansson", test_jansson)`.
- **Dependencies:**
  - GLib test framework.
  - Jansson (`<jansson.h>`).
  - NM test utilities (`nmtst_init`, cleanup macros).
- **Integration role:** Acts as a contract test for the thin adapter layer, catching upstream/API drift early (both at compile time and runtime dispatch table level).
- **Risks:**
  - Tight ABI assumptions (field offsets/sizes) can break with upstream structural changes.
  - Requires Jansson presence; otherwise this coverage is skipped by Meson.
- **Study notes:** This file is primarily a compatibility sentinel, not behavior-heavy JSON logic testing.

## `sources/base-system/networkmanager/src/libnm-glib-aux/tests/test-shared-general.c`

- **Purpose:** Large cross-cutting test suite for `libnm-glib-aux` and related utility helpers (string, path, IP, parsing, random, hash/table, base64, data structures, GVariant compare, etc.).
- **Important symbols/configuration:**
  - Extensive `g_test_add_func()` registration under `/general/*` and `/libnm/compare/*`.
  - Heavy use of compile-time sanity checks (`G_STATIC_ASSERT`, `NM_STATIC_ASSERT_EXPR_*`) to enforce type/layout/constant invariants.
  - Fuzz-style randomized tests using `nmtst_get_rand_*`, `nmtst_rand_buf`, randomized branches/macros.
  - Key utility areas covered:
    - String/vector helpers: `NM_MAKE_STRV`, `nm_strv_cmp_n`, `nm_strndup_a`, `nm_strstrip_avoid_copy`, `nm_strv_dup_packed`.
    - Binary/text codecs: `nm_utils_bin2hexstr_full`, `nm_utils_hexstr2bin_full`, `nm_unbase64char`, `nm_unbase64mem_full`.
    - Path utilities: `nm_path_compare`, `nm_path_equal`, `nm_path_simplify`, `nm_path_find_first_component`, `nm_path_startswith`.
    - IP/network helpers: loopback/netmask/prefix checks, IPv6 subnet-id/common-prefix, inet parsing legacy modes.
    - Containers/algorithms: `nm_prioq_*`, hash table comparators, GArray indexing macros, string tables.
    - System/env parsing: `nm_parse_env_file_full`, UID/name lookups, hostname validation.
    - Variant compare: `nm_g_variant_cmp` across ints/strings/arrays/maps/IP tuple-like variants.
- **Dependencies:**
  - GLib/GObject test stack and data structures.
  - POSIX/network headers and libc behavior (`getpwuid`, `inet_pton`, `HOST_NAME_MAX`).
  - NM internal auxiliary libs and test utilities.
  - Some test vectors adapted from systemd tests (path/base64 cases), indicating behavioral alignment intent.
- **Integration role:** Serves as a broad regression net for foundational helpers reused across NetworkManager; failures here likely indicate low-level behavioral regressions with wide blast radius.
- **Risks:**
  - Randomized tests may produce non-uniform coverage per run; rare branches can be skipped (`nmtst_get_rand_one_case_in(...)` early returns).
  - Environment-sensitive assertions (passwd DB, hostname constants, libc parsing quirks) may vary across platforms/toolchains.
  - File is very large and multi-domain, which can obscure ownership and increase maintenance friction.
- **Study notes:**
  - Treat this as a utility contract suite; map failures by test path prefix first (`/general/...` vs `/libnm/compare/...`).
  - Prioritize deterministic subgroups (path/base64/static assertions) when triaging CI breakage before diving into randomized sections.
  - For parsing/path/IP behavior changes, these tests effectively define backward-compat expectations.

