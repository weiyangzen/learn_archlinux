# Research: sources/gaming/wine/programs/reg/tests/reg_test.h

Source group: `group-020398-25de10a1475a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/reg/tests/import.c`

**Purpose**
- Large conformance suite for `reg import` behavior in Wine, covering parser acceptance/rejection, data typing, comments/whitespace handling, line continuation, key/value create-delete semantics, Unicode/BOM handling, legacy Win3.1 format, and `/reg:32` vs `/reg:64` registry view routing.

**Important symbols/configuration**
- `is_elevated_process()`: probes HKCR write/delete to gate admin-required tests.
- `import_reg(...)`, `write_reg_file(...)`, `write_file(...)`: test harness that writes `test.reg` and executes `reg import`.
- Core test blocks:
  - `test_command_syntax()`
  - `test_import()` (ANSI-oriented massive parser/data matrix)
  - `test_unicode_import()` (UTF-8+BOM/“Version 5.00” paths, wide-file import)
  - `test_import_with_whitespace()` / `test_unicode_import_with_whitespace()`
  - `test_import_win31()` (legacy `REGEDIT` line format into HKCR)
  - `test_registry_view_win32()/win64()/wow64()` (imports into HKLM with `/reg:*`)
- Uses `KEY_BASE`, `REG_EXIT_SUCCESS/FAILURE`, and helper macros from `reg_test.h`.

**Dependencies**
- Windows APIs: registry (`Reg*`), file I/O (`CreateFileA`, `WriteFile`, `DeleteFileA`), process environment (`IsWow64Process`), heap/UTF conversion (`HeapAlloc`, `MultiByteToWideChar`).
- Harness helpers from `add.c` via `reg_test.h`: `run_reg_exe`, `verify_reg`, `verify_key`, `delete_tree`, etc.
- Wine test framework macros (`ok`, `broken`, `win_skip`, `todo_wine_if` via header chain).

**Integration role**
- Acts as the behavioral spec for Wine’s `reg.exe import` implementation.
- Encodes Windows compatibility quirks (including tolerated WinXP divergences) that parser and executor code must preserve.
- Complements `query.c` and `export.c` by validating import-side correctness end-to-end.

**Risks / maintenance hotspots**
- Extremely long, dense case list; easy to regress coverage when editing.
- Many near-duplicate ANSI/Unicode scenarios can drift if one side is updated without the other.
- Environment-sensitive branches (elevation, WOW64, architecture) may hide failures in limited CI environments.
- Output expectations include legacy quirks; changing parser strictness may break intentional compat behavior.

**Study notes**
- Read by test family, not linearly: header/version parsing → value syntax → hex continuation/comment edge cases → key/value deletion → registry view tests.
- Track patterns where success exit code coexists with partial/no registry writes; this is a recurring semantic in parser error handling.
- Pay attention to `broken(...)` clauses: these document known Windows-version behavioral differences and compatibility intent.

---

## `sources/gaming/wine/programs/reg/tests/query.c`

**Purpose**
- Validates `reg query` command behavior: argument parsing, output formatting/content, recursion, value/default-value filters, and registry-view selection across 32/64/WOW64 contexts.

**Important symbols/configuration**
- `read_from_pipe(...)` + `read_reg_output_(...)`: spawns `reg query` via `CreateProcessA`, captures stdout through pipe, returns exit code.
- `compare_query_(...)`: compares captured output with expected multiline strings; supports full or prefix comparison (`cmp_len`) and TODO gating.
- `test_command_syntax()`: rejects malformed flag combos and duplicate `/reg:*`.
- `test_query()`: main functional matrix for HKCU test tree, `/v`, `/ve`, `/s`, missing keys/values, and output shape.
- `create_test_key(REGSAM sam)` + `test_registry_view_*()`: constructs HKLM fixtures for `/reg:32` and `/reg:64` validation.
- `START_TEST(query)`: skips entirely if `reg.exe` unavailable; skips view tests without elevation.

**Dependencies**
- Windows APIs: pipes/process (`CreatePipe`, `SetHandleInformation`, `CreateProcessA`, `ReadFile`, `WaitForSingleObject`, `GetExitCodeProcess`, `TerminateProcess`).
- Shared harness from `reg_test.h`: `run_reg_exe`, key/value create/delete helpers, privilege probe `is_elevated_process()`.
- Relies on fixed expected output literals (`\r\n`, spacing) representing Windows `reg query` textual format.

**Integration role**
- Defines observable CLI contract for `reg query`, especially stdout layout and return-code semantics.
- Serves as regression protection for both command parser and output formatter logic.
- Cross-validates registry view routing behavior in parallel with import-side tests.

**Risks / maintenance hotspots**
- Output-string exactness is brittle (spacing/newline differences can fail tests).
- Buffer `BYTE buf[512]` may constrain future broader output scenarios.
- Uses timeout/termination behavior in subprocess capture; hangs or slow environments can affect reliability.
- Some XP-specific tolerance (`broken(...)`) indicates multi-version behavior variance.

**Study notes**
- Separate concerns while reading: syntax tests, functional query tests, then registry-view tests.
- Understand why some checks use prefix compare (`cmp_len=TRUE`) for recursive filtered outputs.
- Expected-string fixtures (`test1`…`test9c`) are effectively format specs for `reg query`.

---

## `sources/gaming/wine/programs/reg/tests/reg_test.h`

**Purpose**
- Central shared test API for Wine `programs/reg/tests`: constants, helper macros, and function declarations used by `add.c`, `import.c`, `export.c`, `query.c`.

**Important symbols/configuration**
- Common constants:
  - `KEY_WINE`, `KEY_BASE` (test registry root)
  - `REG_EXIT_SUCCESS`, `REG_EXIT_FAILURE`
  - TODO bitmasks (`TODO_REG_TYPE`, `TODO_REG_SIZE`, `TODO_REG_DATA`, `TODO_REG_COMPARE`)
- Location-aware assertion wrappers (inject `__FILE__/__LINE__`):
  - `run_reg_exe`, `verify_reg`, `verify_key`, `add_key`, `delete_tree`, `add_value`, etc.
- Import helpers:
  - `is_elevated_process()`
  - `delete_file(...)`
  - `test_import_str(...)` / `test_import_wstr(...)` → `import_reg(...)`
- Export helpers and shared fixture externs (e.g., `empty_key_test`, `registry_view_test`).

**Dependencies**
- Includes `<windows.h>`, Wine test framework (`wine/test.h`), and C stdio.
- Declares cross-file interfaces; implementations live across sibling test sources (`add.c`, `export.c`, `import.c`).

**Integration role**
- Provides consistency and low-boilerplate plumbing across all reg tests.
- Standardizes diagnostics and TODO handling, improving comparability of failures.
- Acts as the contract layer tying independent test translation units together.

**Risks / maintenance hotspots**
- Macro-heavy API can obscure call sites during debugging if signatures drift.
- Any change to shared constants (`KEY_BASE`, exit-code assumptions) has broad blast radius across tests.
- Declaration/definition mismatch risk across multiple `.c` files if updated unevenly.

**Study notes**
- Start here before reading individual test files; it defines the testing vocabulary.
- Map each macro to its implementation file to understand behavior and side effects quickly.


