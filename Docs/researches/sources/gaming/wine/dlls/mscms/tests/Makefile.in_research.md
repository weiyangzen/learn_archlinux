# Research: sources/gaming/wine/dlls/mscms/tests/Makefile.in

Source group: `group-019057-6da16b19060a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mscms/tests/Makefile.in`

- **Purpose**: Declares the Wine test module for `mscms.dll` and its test sources.
- **Important symbols/config**:
  - `TESTDLL = mscms.dll`: binds tests to the Microsoft Color Management module.
  - `IMPORTS = mscms user32 advapi32`: runtime DLL dependencies required by tests.
  - `SOURCES = profile.c`: single test source in this unit.
- **Dependencies**:
  - Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
  - Windows-compatible DLL exports from `mscms`, plus support from `user32`/`advapi32`.
- **Integration role**:
  - Entry point for compiling and linking `profile.c` into Wine’s conformance test suite.
- **Risks**:
  - If `IMPORTS` drift from actual runtime calls, tests may fail at load/link time rather than API-behavior level.
- **Study notes**:
  - This file is purely wiring; behavior expectations live entirely in `profile.c`.

---

## `sources/gaming/wine/dlls/mscms/tests/profile.c`

- **Purpose**:
  - Comprehensive API-behavior tests for color profile management in `mscms` (ANSI + Unicode), including parameter validation, profile I/O, install/uninstall, association, transforms, and pixel translation.
- **Important symbols/configuration**:
  - Static paths for expected sRGB profile locations relative to system dir:
    - `\color\srgb color space profile.icm`
    - `\spool\drivers\color\srgb color space profile.icm`
  - `have_color_profile` gates expectations for enumeration behavior.
  - `rgbheader[]`: expected ICC header bytes for strict header verification.
  - Helper utilities:
    - `MSCMS_basenameA/W()`: extract filename from path.
    - `have_profile()`: checks presence of any `.icm` in color directory.
  - `START_TEST(profile)` orchestrates setup, runs all test cases, and cleanup.
- **Key dependencies**:
  - Win32/ICM APIs: `GetColorDirectory*`, `OpenColorProfile*`, `Get/SetColorProfile*`, `Install/UninstallColorProfile*`, `Associate/DisassociateColorProfile*`, `CreateMultiProfileTransform`, `TranslateBitmapBits`, etc.
  - Display enumeration via `EnumDisplayDevicesA`.
  - File/heap APIs (`CreateFile*`, `CopyFileA`, `HeapAlloc`, `DeleteFileA`).
  - Wine test framework macros: `ok`, `skip`, `todo_wine_if`, `START_TEST`.
- **Integration role**:
  - Acts as conformance guardrail for Wine’s `mscms` implementation against expected Windows behavior and error codes.
  - Verifies both success paths and many invalid-parameter/error semantics, which are critical for app compatibility.
- **Behavioral coverage highlights**:
  - Strict parameter validation across many APIs, including expected `GetLastError` values.
  - Header/tag read-write correctness (`cprt` tag and ICC header fields).
  - Round-trip install/uninstall checks by probing filesystem presence.
  - Standard profile get/set with permission-aware fallback (`ERROR_ACCESS_DENIED` leads to `skip`).
  - Transform pipeline correctness using known byte-level expectations in `TranslateBitmapBits`.
- **Risks / fragility points**:
  - **Environment-sensitive**: requires actual color profiles and writable/system permissions for some tests.
  - **Stateful operations**: temporarily changes standard color profile and installs/uninstalls profiles; relies on cleanup to restore state.
  - **Platform divergence**: explicit notes for behavior differences (e.g., Vista crash guard, `todo_wine_if` expectations).
  - **Potential leak/cleanup assumptions**: test flow assumes successful cleanup; failures could leave installed profile artifacts.
- **Study notes**:
  - Good reference for expected Windows error contracts in `mscms`.
  - Distinguishes API behavior by handle access mode (`PROFILE_READ` vs `PROFILE_READWRITE`).
  - Demonstrates practical test pattern: discover system artifact -> copy to temp profile -> mutate temp -> verify -> remove.
  - Endianness/field-value assertions (`GetColorProfileFromHandle` vs `GetColorProfileHeader`) are intentional and useful when debugging binary ICC parsing.

