# Research: sources/gaming/wine/dlls/msvcr90/tests/msvcr90.manifest

Source group: `group-019174-aaf329841c3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msvcr90/tests/Makefile.in`
**Purpose**
- Declares the Wine test module build for `msvcr90` CRT behavior validation.

**Important symbols/configuration**
- `TESTDLL = msvcr90.dll`: test target is associated with the `msvcr90` test DLL suite.
- `IMPORTS = msvcr90`: links tests against the CRT under test.
- `SOURCES = msvcr90.c msvcr90.rc`: combines C test logic with resource/manifest embedding.

**Dependencies**
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` semantics).
- Runtime dependency resolution is further driven by the manifest resource in `.rc`.

**Integration role**
- Entry point for test compilation in this directory; wires source, resource, and CRT import into a runnable Wine conformance test binary.

**Risks**
- If `IMPORTS` or source list drifts from actual test expectations, tests may compile but validate the wrong CRT binding behavior.

**Study notes**
- Read together with `msvcr90.rc` and `msvcr90.manifest`; this Makefile is minimal and delegates runtime binding details to those files.

---

## `sources/gaming/wine/dlls/msvcr90/tests/msvcr90.c`
**Purpose**
- Large Wine conformance test suite for `msvcr90` APIs and internals, focusing on secure CRT APIs, locale/thread state, exception/typeinfo internals, floating-point behavior, file I/O bookkeeping, and Windows parity edge cases.

**Important symbols/configuration**
- Expectation harness macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED` for invalid parameter handler verification and `errno` assertions.
- Internal CRT structure mirrors:
  - `ioinfo`, `__pioinfo` (fd table internals).
  - `__thread_data` (thread-local CRT state).
  - RTTI/exception structs: `type_info`, `cxx_type_info`, `cxx_exception_type`, etc.
- Dynamic symbol loading in `init()` via `GetProcAddress`:
  - Internal exports like `__pioinfo`, `_sys_nerr`, `_sys_errlist`.
  - Decorated C++ symbols vary by arch (`__i386__`, `__arm__`, 64-bit).
- Architecture-specific call emulation for `__thiscall` (`call_func1`, `call_func2`) and i386-only tests (`_fpieee_flt`).
- `START_TEST(msvcr90)` orders tests deliberately; `_get_current_locale` runs first due to noted native leak behavior.

**Dependencies**
- Wine test framework (`wine/test.h`, `ok`, `todo_wine`, `win_skip`, `skip`).
- Win32 APIs (`kernel32`, threading/events, file attributes).
- CRT exports, including undocumented/internal ones.
- Locale availability on host (“English”, DBCS locales) affects branch coverage.

**Integration role**
- Acts as a compatibility contract: codifies expected native MSVCR90 behavior so Wine CRT implementation regressions are caught.
- Bridges ABI-sensitive behavior across platforms/architectures with conditional logic and decorated-name lookup.

**Risks**
- Brittle against CRT internal layout/name changes (especially decorated symbols and private structs).
- Locale-dependent tests can be flaky/skipped across environments.
- Some native crash paths intentionally disabled (`if (0)` blocks), leaving known blind spots.
- Arch divergence (`_WIN64`/`__i386__`) can hide platform-specific regressions if not tested broadly.

**Study notes**
- Best read by functional clusters:
  - Invalid-parameter and secure API semantics (`_itoa_s`, `_sopen_s`, `qsort_s`, `bsearch_s`, etc.).
  - Locale/refcount lifecycle (`test__get_current_locale`) as a key deep-internals section.
  - RTTI/exception tests (`test_typeinfo`, `test_is_exception_typeof`, `test__AdjustPointer`) for C++ ABI compatibility.
  - `test_ioinfo_flags` for practical insight into CRT fd mode/unicode/text flags.
- `todo_wine` markers indicate known behavior gaps vs native and should be tracked as conformance debt.

---

## `sources/gaming/wine/dlls/msvcr90/tests/msvcr90.manifest`
**Purpose**
- Declares side-by-side assembly dependency so tests resolve against VC90 CRT identity.

**Important symbols/configuration**
- Assembly identity: `Wine.msvcr90.Test`, version `1.0.0.0`.
- Dependency identity: `microsoft.vc90.crt`, version `9.0.20718.0`, token `1fc8b3b9a1e18e3b`, `processorArchitecture="*"`.

**Dependencies**
- Windows SxS manifest loader behavior.
- Correct manifest embedding by resource script (`RT_MANIFEST` in `.rc`).

**Integration role**
- Ensures runtime binding semantics reflect VC90 CRT deployment expectations during test execution.

**Risks**
- Hardcoded CRT version/token can cause binding mismatch if environment lacks matching assembly policy or uses incompatible redirection.

**Study notes**
- This file is passive but critical: many conformance results depend on loading the intended CRT flavor.

---

## `sources/gaming/wine/dlls/msvcr90/tests/msvcr90.rc`
**Purpose**
- Embeds the manifest into the test binary as a Win32 resource.

**Important symbols/configuration**
- `1 RT_MANIFEST msvcr90.manifest`.
- `/* @makedep: msvcr90.manifest */` ties build dependency tracking to manifest changes.

**Dependencies**
- `winuser.h` for resource constants.
- Build tooling honoring `@makedep`.

**Integration role**
- Connects manifest metadata to actual executable image so SxS CRT dependency in `msvcr90.manifest` is active at runtime.

**Risks**
- Missing or incorrect resource embedding would silently change CRT resolution behavior and invalidate conformance assumptions.

**Study notes**
- Small file, high leverage: verify resource inclusion when diagnosing “tests pass/fail only on some machines” issues.

