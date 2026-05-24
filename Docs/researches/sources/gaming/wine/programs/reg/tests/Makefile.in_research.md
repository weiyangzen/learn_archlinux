# Research: sources/gaming/wine/programs/reg/tests/Makefile.in

Source group: `group-020397-e4fd53a4d066`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/reg/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `reg.exe` subcommand behavior.
- **Important symbols/config**:
  - `TESTDLL = reg.exe`: builds tests into the `reg.exe` test DLL target.
  - `IMPORTS = advapi32`: links against Win32 registry/process APIs.
  - `SOURCES = add.c copy.c delete.c export.c import.c query.c`: test coverage split by command.
- **Dependencies**: Wine test harness/build system conventions for `Makefile.in`; `advapi32` APIs used by test code.
- **Integration role**: Entry point in build graph for all registry CLI tests under `programs/reg/tests`.
- **Risks**:
  - Missing file in `SOURCES` silently drops command coverage.
  - Import mismatch can cause link/runtime failures in helper functions.
- **Study notes**: This file shows test scope quickly; behavioral detail is in each `*.c`.

## FILE: `sources/gaming/wine/programs/reg/tests/add.c`
- **Purpose**: End-to-end tests for `reg add`, including parsing, data-type conversion, key/value semantics, and WOW64 registry view routing.
- **Important symbols/config**:
  - Helper layer: `run_reg_exe_`, `verify_reg_`, `verify_key_`, `add_key_`, `delete_tree_`, etc. These are reusable test primitives for process execution and registry assertions.
  - Exit expectations: `REG_EXIT_SUCCESS`/`REG_EXIT_FAILURE`.
  - Compatibility markers: `broken(...)`, `todo_wine_if(...)`, `TODO_REG_*` flags encode known Windows/Wine divergences.
  - Privilege/environment gates: `is_elevated_process()`, `IsWow64Process()`.
- **Dependencies**:
  - `reg_test.h` (macros/constants like `KEY_BASE`, helpers, TODO flags).
  - Win32 APIs: `CreateProcessA`, `WaitForSingleObject`, `Reg*`, `HeapAlloc/Free`.
- **Integration role**:
  - Defines expected CLI contract for `reg add` across types: `REG_SZ`, `REG_EXPAND_SZ`, `REG_BINARY`, `REG_DWORD`, `REG_DWORD_BIG_ENDIAN`, `REG_QWORD`, `REG_MULTI_SZ`, `REG_NONE`.
  - Provides cross-architecture behavior expectations for `/reg:32` and `/reg:64`.
- **Risks**:
  - `run_reg_exe_` uses fixed `char cmdline[256]` + `strcpy`; long command strings could overflow in future edits.
  - 10s process timeout may cause flakes on slow/loaded CI.
  - Architecture/elevation-conditional tests can mask regressions when skipped.
  - Some assertions intentionally tolerate legacy WinXP behavior, so strictness is reduced.
- **Study notes**:
  - Good reference for nuanced parsing edge cases (duplicate switches, malformed numeric literals, slash/backslash handling, escaped `\0` semantics).
  - `test_reg_dword_big_endian()` documents Windows quirk: big-endian type behaves like little-endian in practice.

## FILE: `sources/gaming/wine/programs/reg/tests/copy.c`
- **Purpose**: Verifies `reg copy` for syntax, data fidelity, overwrite behavior, subtree copy (`/s`), ordering, special encodings, and registry-view isolation.
- **Important symbols/config**:
  - `COPY_SRC = KEY_WINE "\\reg_copy"`: canonical source key root for scenarios.
  - Uses export-based oracle checks: `reg export ...` + `compare_export(...)` against expected fixture strings from `export.c`.
  - `create_test_key(REGSAM sam)`: reusable setup for view-specific (`KEY_WOW64_*`) tests.
- **Dependencies**:
  - `reg_test.h` helpers plus expected-content symbols (`empty_key_test`, `simple_data_test`, etc.) declared in `export.c`.
  - Win32 registry APIs for setup/verification.
- **Integration role**:
  - Bridges command behavior between `copy` and `export` by validating copied state via serialized `.reg` output.
  - Confirms copy semantics for values-only (no `/s`) vs values+subkeys (`/s`).
- **Risks**:
  - Cross-file dependency on expected export fixtures can couple failures: export-format changes may break copy tests even if copy logic is correct.
  - Heavy use of on-disk temp file `file.reg`; potential collision if parallelized without isolation.
  - Key class behavior (`test_copy_key_class`) encodes a non-obvious rule (class not preserved); changes may look like regressions.
- **Study notes**:
  - Strong coverage of pathological content: embedded nulls, escaped null strings, undefined/custom registry types (`0x100`, `0xabcd`), slash-rich names.
  - Useful for understanding intended overwrite semantics: destination default value may remain while named values are replaced.

## FILE: `sources/gaming/wine/programs/reg/tests/delete.c`
- **Purpose**: Tests `reg delete` argument validation, value deletion modes (`/v`, `/ve`, `/va`), key/subkey removal, and WOW64 view targeting.
- **Important symbols/config**:
  - `test_command_syntax()` enforces switch exclusivity and duplicate `/reg:*` rejection.
  - `test_delete()` validates practical deletion flows and post-conditions.
  - View-scoped fixtures via `create_test_key(REGSAM sam)` and `/reg:32`/`/reg:64`.
- **Dependencies**:
  - `reg_test.h` helpers and constants.
  - Win32 registry APIs and process execution helpers.
- **Integration role**:
  - Defines destructive-operation contract for `reg.exe`; complements `add` and `copy` by checking cleanup/removal paths.
  - Ensures delete behavior is view-correct under 32-bit, 64-bit, and WOW64 conditions.
- **Risks**:
  - Tests rely on key absence/presence sequencing; leftover state from prior failures can cascade.
  - Requires elevated privileges for HKLM view tests; skip paths may hide platform-specific regressions.
- **Study notes**:
  - Includes valuable path/value-name parsing checks (`https://...`, `count/up`, `\\foo\\bar`, literal `\0` in names).
  - Confirms second delete on missing key should fail (important idempotency expectation).

## FILE: `sources/gaming/wine/programs/reg/tests/export.c`
- **Purpose**: Validates `reg export` syntax and exact serialized `.reg` output for many data shapes and types.
- **Important symbols/config**:
  - `compare_export_()`: core comparator that reads exported UTF-16 file, converts expected UTF-8 fixture to wide string, compares, then deletes output file.
  - Large fixture set (`empty_key_test`, `complex_data_test`, `embedded_null_test`, etc.) acts as golden outputs.
  - `TODO_REG_COMPARE` used where Wine/Windows ordering differs (notably value order).
- **Dependencies**:
  - `reg_test.h` (including `delete_file_`, helper macros).
  - CRT I/O (`fopen/fseek/ftell/fread`) and Win32 conversion/memory APIs.
  - Registry setup helpers and import helper `test_import_wstr(...)`.
- **Integration role**:
  - Canonical serialization contract for `reg.exe`; also indirectly supports `copy.c` validation through shared fixtures.
  - Encodes escaping rules, hex formatting, line continuation format, BOM/header expectations.
- **Risks**:
  - Comparator assumes expected encoding/terminator layout; any intentional format drift triggers broad failures.
  - Uses file-size arithmetic and whole-file memory buffering; robust for test sizes, but fragile pattern if reused for large files.
  - Order sensitivity is partially relaxed via TODOs, so deterministic ordering bugs may be under-reported.
- **Study notes**:
  - Best source for exact expected textual `.reg` representation (escaping quotes/backslashes, multi-string hex blocks, custom hex type tags).
  - Registry view tests define failure/success matrix for `/reg:32` vs `/reg:64` depending on process/OS bitness.

