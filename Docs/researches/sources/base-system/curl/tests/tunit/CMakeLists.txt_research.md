# Research: sources/base-system/curl/tests/tunit/CMakeLists.txt

Source group: `group-001399-be7f98bac826`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/tunit/.gitignore`
- **Purpose:** Keeps generated unit-test bundle artifacts out of VCS.
- **Important symbols/config:** Ignores `tunits` (built binary) and `tunits.c` (generated unity source).
- **Dependencies:** Coupled to naming in `Makefile.inc` (`BUNDLE = tunits`) and generator steps in build files.
- **Integration role:** Prevents noisy diffs during local/test builds.
- **Risks:** If `BUNDLE` name changes and ignore list is not updated, generated files may appear as untracked.
- **Study notes:** Confirms this test suite is generated/aggregated rather than compiled from independent test executables.

## `sources/base-system/curl/tests/tunit/CMakeLists.txt`
- **Purpose:** CMake build path for tool unit tests, generating a unity test source and building `tunits`.
- **Important symbols/config:**
  - `curl_transform_makefile_inc(...)` imports `BUNDLE`, `FIRST_C`, `TESTS_C` from `Makefile.inc`.
  - `_CURL_TESTS_CONCAT` toggles `mk-unity.pl --concat`.
  - Custom command generates `${BUNDLE}.c` via `scripts/mk-unity.pl --test ${TESTS_C}`.
  - Links `${BUNDLE}` against `curltool` and `${LIB_SELECTED}`.
  - Includes test/lib/src/lib headers; sets `UNITY_BUILD OFF`.
  - Optional clang-tidy target when not concatenated.
- **Dependencies:** Perl, `scripts/mk-unity.pl`, `Makefile.inc`, all listed test sources, curl build macros/functions.
- **Integration role:** Mirrors Automake behavior for CMake users and hooks into target `tt`.
- **Risks:** Build reproducibility depends on generator script + include paths; divergence from `Makefile.am` can cause backend-specific test behavior.
- **Study notes:** Key bridge is `Makefile.inc` shared metadata, reducing duplication across build systems.

## `sources/base-system/curl/tests/tunit/Makefile.am`
- **Purpose:** Automake build/test definition for tool unit tests.
- **Important symbols/config:**
  - `AM_CPPFLAGS` includes curl/tool/libtest headers with source/build precedence.
  - Includes shared `Makefile.inc` (defines `BUNDLE`, `FIRST_C`, `TESTS_C`).
  - `BUILD_UNITTESTS` gates generation/compilation of `$(BUNDLE)`.
  - Generates `$(BUNDLE).c` using `mk-unity.pl --test`.
  - `LDADD` links `libcurltool.la` + `libcurl.la`.
  - `checksrc` runs `scripts/checksrc.pl` against tests and generated bundle.
- **Dependencies:** Automake/autoconf vars, Perl scripts, top-level built libs.
- **Integration role:** Primary autotools pipeline for building tool-side unit tests and source-style checks.
- **Risks:** Conditional build flags (`BUILD_UNITTESTS`, `DEBUGBUILD`, CI-related checks) can hide failures in some environments.
- **Study notes:** Explicit `LIBS = $(BLANK_AT_MAKETIME)` avoids accidental global link pollution.

## `sources/base-system/curl/tests/tunit/Makefile.inc`
- **Purpose:** Shared test manifest consumed by both CMake and Automake.
- **Important symbols/config:**
  - `BUNDLE = tunits`
  - `FIRST_C = ../libtest/first.c`
  - `TESTS_C` list: `tool1394.c`, `tool1604.c`, `tool1621.c`, `tool1622.c`, `tool1623.c`, `tool1720.c`
- **Dependencies:** Referenced by `CMakeLists.txt` and `Makefile.am`.
- **Integration role:** Single source of truth for tool unit test composition.
- **Risks:** Adding/removing tests requires this file update; missing entries silently exclude tests.
- **Study notes:** `FIRST_C` indicates common test harness bootstrap inclusion in generated unity file.

## `sources/base-system/curl/tests/tunit/README.md`
- **Purpose:** Declares scope: tool-function unit tests, separate from libcurl internal unit tests.
- **Important symbols/config:** Conceptual separation only; no runtime config.
- **Dependencies:** None direct.
- **Integration role:** Maintainer guidance on why these tests live outside `tests/unit`.
- **Risks:** Minimal; short doc may not explain execution flow for new contributors.
- **Study notes:** Confirms “tool vs library” boundary is intentional architectural choice.

## `sources/base-system/curl/tests/tunit/tool1394.c`
- **Purpose:** Validates `parse_cert_parameter()` parsing of `-E` certificate argument (`cert[:passphrase]`) including escapes.
- **Important symbols/config:**
  - Test table with expected `cert` and `passwd`.
  - Handles escaped colon/backslash cases and `pkcs11:` scheme passthrough.
  - Extra Windows path cases under `_WIN32`.
- **Dependencies:** `unitcheck.h`, `tool_getparam.h`, `parse_cert_parameter`, `curlx_free`.
- **Integration role:** Protects CLI cert option parsing correctness across path/escape edge cases.
- **Risks:** Table-driven coverage is strong but static; future syntax changes may require broad fixture updates.
- **Study notes:** Error-path expectation is subtle: when parser errors, test expects `certname` behavior consistent with implementation contract.

## `sources/base-system/curl/tests/tunit/tool1604.c`
- **Purpose:** Tests `sanitize_file_name()` behavior on Windows/DOS platforms.
- **Important symbols/config:**
  - Compiled behavior only under `_WIN32 || MSDOS`; otherwise test is skipped.
  - Exercises flags: `SANITIZE_ALLOW_PATH`, `SANITIZE_ALLOW_RESERVED`.
  - Validates transformations for control chars, reserved chars/names (`com1`), ADS-like patterns, UNC/device paths.
  - Checks both output string and `SANITIZEcode`.
- **Dependencies:** `tool_cfgable.h`, `tool_doswin.h`, sanitizer enums/functions, unit harness.
- **Integration role:** Guards platform-specific filename hardening logic used by tool output/file operations.
- **Risks:** Non-Windows CI may not execute real assertions; risk of unnoticed regressions on Windows-only code paths.
- **Study notes:** Includes helper formatters for debug clarity (`getflagstr`, `getcurlcodestr`), useful when extending cases.

## `sources/base-system/curl/tests/tunit/tool1621.c`
- **Purpose:** Tests `stripcredentials()` URL sanitization for xattr-related metadata paths.
- **Important symbols/config:**
  - Entire test gated by `USE_XATTR`.
  - Additional cases conditional on protocol features (`USE_SSL`, `CURL_DISABLE_*`).
  - Verifies credential removal and rejection of malformed hosts.
- **Dependencies:** `tool_xattr.h`, feature macros, `curl_free`.
- **Integration role:** Ensures credentials are stripped before writing URL-like metadata, reducing leakage risk.
- **Risks:** Feature-macro gating means runtime coverage depends heavily on build config matrix.
- **Study notes:** Expected `"(null)"` sentinel indicates deliberate failure output for unsupported/bad URLs.

## `sources/base-system/curl/tests/tunit/tool1622.c`
- **Purpose:** Verifies progress-format helpers `timebuf()` and `max5data()`.
- **Important symbols/config:**
  - Enforces fixed output widths (8 for time, 5 for data).
  - Runs growth sequence (`secs = secs*2+1`) over 63 iterations.
  - Has exact-value oracle tables for boundary formatting (`>99999y`, `999T`, etc.).
- **Dependencies:** `tool_progress.h`, unit macros, `FMT_OFF_T`.
- **Integration role:** Protects stable human-readable progress meter formatting in curl tool UX.
- **Risks:** Formatting expectations are strict; locale/format policy changes will break tests by design.
- **Study notes:** Good reference file when changing progress display rules; update exact tables first.

## `sources/base-system/curl/tests/tunit/tool1623.c`
- **Purpose:** Tests `GetSizeParameter()` numeric parser for byte-size CLI arguments.
- **Important symbols/config:**
  - Covers integers, suffix multipliers (`b/k/m/g/t/p`), fractional units, leading zeros.
  - Validates overflow limits and specific error codes:
    - `PARAM_BAD_USE`
    - `PARAM_NUMBER_TOO_LARGE`
    - `PARAM_BAD_NUMERIC`
  - Includes near-`curl_off_t` max edge cases.
- **Dependencies:** `tool_getparam.h`, parser error enum `ParameterError`.
- **Integration role:** Prevents incorrect size parsing in options that accept transfer/limit sizes.
- **Risks:** Hardcoded exact results for fractional scaling can be sensitive to rounding-policy refactors.
- **Study notes:** This is the highest-value regression suite for size parser correctness/overflow safety.

## `sources/base-system/curl/tests/tunit/tool1720.c`
- **Purpose:** Tests directory hierarchy creation tracing via `create_dir_hierarchy()` and dynbuf trace capture.
- **Important symbols/config:**
  - Uses paired input/expected trace strings in `check[]`.
  - Expected trace format concatenates created directory levels with `|`.
  - Includes Windows path variants under `_WIN32 || MSDOS`.
  - Uses `create_dir_hierarchy_trace_dynres()` to inspect internal side effects.
- **Dependencies:** `tool_dirhie.h`, `dynbuf` helpers (`curlx_dyn_*`), unit framework.
- **Integration role:** Verifies path-splitting/dir-creation behavior for output paths used by tool file writing.
- **Risks:** Depends on trace instrumentation contract; if trace format changes, tests fail even if behavior is functionally equivalent.
- **Study notes:** `"(null)"` expectation for non-directory inputs indicates “no hierarchy work performed” semantics.

