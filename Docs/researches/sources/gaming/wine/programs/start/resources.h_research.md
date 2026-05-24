# Research: sources/gaming/wine/programs/start/resources.h

Source group: `group-020424-1ce0ea8821df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/start/Makefile.in`
**Purpose**
Build recipe for Wine’s `start.exe` program module.

**Important symbols/config**
- `MODULE = start.exe`: output binary name.
- `IMPORTS = shell32 user32`: links against Win32 shell/UI DLL APIs used by launcher logic.
- `EXTRADLLFLAGS = -mconsole -municode`: console subsystem + wide-char entry/runtime.
- `SOURCES = start.c start.rc`: C logic plus resources (localized strings).

**Dependencies**
- Wine build system conventions (`Makefile.in` variables).
- Runtime API usage in `shell32`/`user32` implied by imports.

**Integration role**
Declares this utility as a standalone Wine program participating in Wine’s program set, with Unicode console behavior expected by `wmain` and string resources.

**Risks**
- Import list drift: if code starts using APIs from other DLLs without updating imports, link/runtime issues can appear.
- Console/Unicode flags are behavior-critical for argument and output fidelity.

**Study notes**
- Cross-check with sibling Wine program `Makefile.in` files for shared patterns (imports, subsystem flags).
- Validate whether `/machine` path needs additional imports on some architectures.

---

## `sources/gaming/wine/programs/start/resources.h`
**Purpose**
Defines numeric resource IDs for runtime-loaded user-facing messages.

**Important symbols/config**
- `STRING_USAGE 101`
- `STRING_EXECFAIL 103`
- `STRING_UNIXFAIL 104`

**Dependencies**
- Included by both `start.c` and `start.rc`.
- Uses `<windef.h>` for Windows type/macros consistency.

**Integration role**
Provides stable contract between compiled resources (`.rc`) and runtime string lookups (`LoadStringW` in error/usage paths).

**Risks**
- ID mismatch between header and `.rc` silently causes wrong/missing messages.
- Sparse numbering (missing 102) is fine but can confuse maintenance if undocumented.

**Study notes**
- When adding new diagnostics, reserve IDs here first, then update `start.rc` and callsites.

---

## `sources/gaming/wine/programs/start/start.c`
**Purpose**
Implements Wine-compatible `start.exe`: parses Windows-style `start` options, resolves/launches targets via `CreateProcessW` or `ShellExecuteExW`, optionally waits and propagates exit code.

**Important symbols/config**
- `WINE_DEFAULT_DEBUG_CHANNEL(start)`: debug routing.
- Output/error helpers:
  - `output()`: console write with OEM fallback for redirected output.
  - `fatal_error()`, `fatal_string_error()`, `fatal_string()`, `usage()`.
- Argument/command-line handling:
  - `build_command_line()`: Windows-correct quoting/escaping reconstruction.
  - `parse_title()`: strips quotes from first quoted arg as window title.
  - `parse_command_line()`: main option parser.
- Path handling:
  - `search_path()`: PATH/PATHEXT executable lookup (cmd-like behavior).
  - `get_dos_filename()`: `/unix` translation via `\\?\unix...` + `GetFinalPathNameByHandleW`.
  - `get_parent_dir()`: derives working directory fallback.
- Global `opts` struct:
  - `SHELLEXECUTEINFOW sei`, `creation_flags`, optional `machine`, `cp_inherit`.
- Launch flow in `wmain()`:
  - If `GetBinaryTypeW` succeeds: direct `CreateProcessW` (ensures quoted executable behavior, supports `/machine`).
  - Else `ShellExecuteExW`; fallback tries PATHEXT suffixes manually on failure.
  - `/wait` behavior: job object + wait + exit code propagation.

**Dependencies**
- Win32: process creation, shell execution, environment, path/file APIs, job objects.
- Wine debug/log macros.
- Resource strings from `resources.h`/`start.rc`.

**Integration role**
Bridges command-shell UX compatibility and Wine runtime launch semantics:
- Emulates `cmd start` option surface.
- Adds Wine-specific extensions (`/unix`, `/exec`, `/progIDOpen`).
- Preserves Unix-side process control expectations with job-object kill-on-close when waiting.

**Risks**
- Memory-lifetime leaks: several `malloc/wcsdup` results are never freed (acceptable at process-exit scale, but still debt).
- `/d` quoted-path handling rewrites pointer into duplicated buffer (`lpDirectory = dup+1`), making ownership non-obvious.
- `get_dos_filename()` may return shifted pointer (`path += 4`), obscuring original allocation base.
- `InitializeProcThreadAttributeList` usage does not show retry-on-size pattern/error checks; robustness risk.
- Manual PATH/PATHEXT parsing and quoting logic is subtle and regression-prone.
- Option coverage partly stubbed (`/i`, `/node`, `/affinity` ignored), which may differ from user expectations.

**Study notes**
- Compare behavior against `programs/cmd` implementations referenced in comments for parity.
- Add targeted tests for quoting edge cases, `/unix` path conversion, and `/wait` exit-code propagation.
- Validate `/machine` behavior across x86/x64/arm Wine builds.

---

## `sources/gaming/wine/programs/start/start.rc`
**Purpose**
Defines English string resources for help text and fatal error messages used by `start.exe`.

**Important symbols/config**
- Includes `resources.h` to bind IDs.
- `#pragma makedep po`: participates in localization/translation dependency flow.
- `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`.
- `STRINGTABLE` entries:
  - `STRING_USAGE`: detailed CLI help/options, includes Wine extensions.
  - `STRING_EXECFAIL`: launch/association failure text.
  - `STRING_UNIXFAIL`: Unix→DOS translation failure text.

**Dependencies**
- Consumed at runtime through `LoadStringW` in `start.c`.
- Translation tooling via PO/makedep pipeline.

**Integration role**
Centralizes user-visible CLI text, enabling localization without changing executable logic.

**Risks**
- Help text can drift from actual parser behavior (notably ignored options and exact case like `/ProgIDOpen` vs parser).
- Formatting consistency in resource syntax must stay valid for RC compiler and translators.

**Study notes**
- Keep option docs synchronized with `parse_command_line()` behavior.
- If new options/errors are added, update both resource IDs and localized strings in lockstep.

