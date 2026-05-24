# Research: sources/gaming/wine/programs/find/resources.h

Source group: `group-020362-585a48bd8044`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/programs/find/Makefile.in`
- **Purpose**: Build recipe for Wine’s `find.exe` program (console Unicode variant).
- **Important config/symbols**:
  - `MODULE = find.exe`
  - `EXTRADLLFLAGS = -mconsole -municode` (console subsystem + wide-char entrypoint)
  - `SOURCES = find.c find.rc`
  - `IMPORTS = user32 kernelbase`
- **Dependencies**: Runtime APIs primarily from Win32 base/user layers; resource strings from `find.rc`.
- **Integration role**: Wires C logic + resources into a Windows-compatible command-line tool inside Wine’s `programs` suite.
- **Risks**:
  - Dependency visibility is tight; C code uses `StrStrIW` (`shlwapi.h`) while imports list does not explicitly name `shlwapi`, so compatibility depends on Wine/API forwarding behavior.
- **Study notes**: Good anchor file for understanding link/runtime expectations before reviewing behavior in `find.c`.

### FILE: `sources/gaming/wine/programs/find/find.c`
- **Purpose**: Implements a simplified Windows `find` command: search text in stdin or files, optional case-insensitive mode (`/i`) and count mode (`/c`).
- **Important symbols/configuration**:
  - Flags/state: `flag_case_sensitive`, `flag_line_count`, global `line_count`.
  - I/O helpers: `read_char_from_handle`, `read_line_from_handle`, `write_to_stdout`.
  - Match logic: `run_find_for_line` using `wcsstr` or `StrStrIW`.
  - UX/messages: `output_resource_message` loads IDs from resources.
  - Entry: `wmain` parses args, opens files, controls exit code (`0` if any match, else `1`, parse errors `2`).
- **Dependencies**:
  - Win32: `ReadFile`, `WriteFile`, `CreateFileW`, `GetStdHandle`, `LoadStringW`, `CloseHandle`.
  - Charset conversion: `MultiByteToWideChar`, `WideCharToMultiByte` with `CP_ACP`.
  - String APIs: CRT wide APIs + `StrStrIW`.
  - Wine debug channel macros.
- **Integration role**: Core behavior layer for this tool; consumes resource strings and is packaged via the module Makefile.
- **Risks**:
  - `line_count` is global and not reset per file; `/c` across multiple files appears cumulative.
  - `wcscpy(file_path_upper, file_paths[i])` into `MAX_PATH` buffer can overflow on long paths.
  - Any argument starting with `/` is treated as a switch, so a search term beginning with `/` is rejected.
  - `CP_ACP` conversions may mis-handle non-ACP input/output (UTF-8 pipelines).
  - Buffering in `read_char_from_handle` is static global state (not handle-scoped); safe for current serial flow but fragile for future concurrency/refactor.
- **Study notes**:
  - Verify behavior parity vs Windows for `/c` formatting/count scope and file header output.
  - Add tests for long paths, slash-prefixed patterns, mixed encodings, and CRLF/LF handling.

### FILE: `sources/gaming/wine/programs/find/find.rc`
- **Purpose**: Defines user-facing string resources for error/report messages.
- **Important symbols/configuration**:
  - `IDS_INVALID_PARAMETER`: parameter format error
  - `IDS_INVALID_SWITCH`: switch parsing error
  - `IDS_FILE_NOT_FOUND`: formatted with `%s`
- **Dependencies**: IDs declared in `resources.h`; loaded at runtime via `LoadStringW`.
- **Integration role**: Localizable message surface for `find.c` without hardcoding literals in logic.
- **Risks**:
  - Fixed wording/format assumptions in C (`wsprintfW`) couple tightly to resource content.
- **Study notes**: Message IDs and format specifiers must stay aligned with `find.c` call sites.

### FILE: `sources/gaming/wine/programs/find/resources.h`
- **Purpose**: Central ID definitions for `find` resource strings.
- **Important symbols/configuration**:
  - `IDS_INVALID_PARAMETER 1000`
  - `IDS_INVALID_SWITCH 1001`
  - `IDS_FILE_NOT_FOUND 1002`
  - Include guard `__WINE_FIND_RESOURCES_H`.
- **Dependencies**: Shared by resource script and C implementation.
- **Integration role**: Prevents ID drift between compile-time resource table and runtime lookups.
- **Risks**:
  - Any ID mismatch or renumbering without synchronized updates breaks message retrieval.
- **Study notes**: Small but critical contract file; low complexity, high coupling significance.

