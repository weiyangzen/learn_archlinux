# Research: sources/gaming/wine/programs/tasklist/tasklist.rc

Source group: `group-020429-c86516235265`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/tasklist/Makefile.in`
- **Purpose**: Build script for Wine’s `tasklist` program target (`tasklist.exe`).
- **Important symbols/config**:
  - `MODULE = tasklist.exe`
  - `IMPORTS = user32` (links Win32 UI/user subsystem APIs used indirectly by resource/message loading)
  - `EXTRADLLFLAGS = -mconsole -municode` (console app, wide-char entrypoint)
  - `VER_PRODUCTVERSION = 6,1,7601,16385` (Windows-version-like metadata)
  - `SOURCES = tasklist.c tasklist.rc`
- **Dependencies**: Wine build system + `user32` import + resource compiler for `.rc`.
- **Integration role**: Registers this utility under Wine `programs/`, producing a command-line executable aligned with Windows `tasklist`.
- **Risks**:
  - Minimal import list may hide transitive assumptions if code starts using additional DLL APIs.
  - Version metadata drift vs intended Windows compatibility target.
- **Study notes**: Good starting point for understanding binary type (Unicode console tool) and source/resource composition.

### `sources/gaming/wine/programs/tasklist/tasklist.c`
- **Purpose**: Implements `tasklist` CLI behavior: parse options, enumerate processes, gather per-process session/memory info, filter, and print in `TABLE`/`CSV`/`LIST`.
- **Important symbols/config**:
  - Entry: `wmain`.
  - Output helpers: `tasklist_message`, `tasklist_error` (resource-string driven).
  - Core flow: `enumerate_processes` → `tasklist_get_process_info` → `tasklist_check_filters` → `tasklist_print`.
  - Locale formatting: `tasklist_get_memory_format` + `GetNumberFormatW`.
  - Filter parsing supports `IMAGENAME|PID|SESSION|SESSIONNAME|MEMUSAGE` with ops `EQ/NE/GT/LT/GE/LE`.
- **Dependencies**:
  - Win32 APIs: ToolHelp (`CreateToolhelp32Snapshot`, `Process32First/NextW`), process/session APIs (`OpenProcess`, `ProcessIdToSessionId`), PSAPI (`GetProcessMemoryInfo`), locale APIs (`GetLocaleInfoW`, `GetNumberFormatW`), resource loading (`LoadStringW`).
  - Wine diagnostics: `WINE_TRACE/WARN/ERR/FIXME`.
- **Integration role**: User-facing compatibility utility in Wine’s command-line toolset; relies on resource IDs from `tasklist.h/.rc`.
- **Risks**:
  - `memory_counters` is used for `memory_usage_value` even when `GetProcessMemoryInfo` fails; potential uninitialized read.
  - `enumerate_processes` failure returns `NULL`, but caller iterates without null-check (safe only because `process_count` is zeroed; still fragile).
  - `/fi` parsing mutates `argv[i+1]` via `wcstok`, which can be surprising if argument reuse is expected.
  - Fixed-size string fields (`32` chars) may truncate long image names or formatted values.
- **Study notes**:
  - Behavior intentionally permissive: unknown options/filters are often ignored with warnings.
  - Session name mapping is simplified to `Services` for session `0`, else `Console` (not full Windows session naming).

### `sources/gaming/wine/programs/tasklist/tasklist.h`
- **Purpose**: Shared definitions for tasklist resources, enums, and in-memory data structures.
- **Important symbols/config**:
  - `MAXSTRING 8192` for message/resource buffers.
  - Resource IDs (`STRING_USAGE`, `STRING_INVALID_SYNTAX`, etc.).
  - Enums: `tasklist_format`, `tasklist_filter_name`, `tasklist_filter_operator`.
  - Structs:
    - `tasklist_filter` linked-list node.
    - `tasklist_process_info` printable and numeric fields.
    - `tasklist_options` (`no_header`, `format`, filters head).
- **Dependencies**: `windef.h` for Windows primitive types (`DWORD`, `WCHAR`, `BOOL`).
- **Integration role**: Contract between C implementation and RC resources; centralizes CLI/filter model.
- **Risks**:
  - Hardcoded 32-char buffers in `tasklist_process_info` create truncation pressure.
  - Resource ID coupling requires synchronized maintenance with `.rc`.
- **Study notes**: Enums map directly to parser branches in `wmain` and evaluator branches in `tasklist_check_filters`.

### `sources/gaming/wine/programs/tasklist/tasklist.rc`
- **Purpose**: Defines localized string resources for output labels and error/help text.
- **Important symbols/config**:
  - Includes `tasklist.h` IDs.
  - `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`.
  - `STRINGTABLE` entries for usage, headers, unit suffix (`"K"`), and syntax/filter errors.
  - `#pragma makedep po` indicates translation/PO dependency handling in Wine build.
- **Dependencies**: Resource IDs from header; Wine resource build/localization pipeline.
- **Integration role**: Decouples user-visible text from logic, enabling localization and consistent messaging.
- **Risks**:
  - English-only table here; missing translations reduce parity in localized environments.
  - Text changes can impact expected CLI output formatting/tests.
- **Study notes**: `tasklist.c` is fully resource-driven for user-facing strings, so compatibility tweaks often happen here first.

