# Research: sources/gaming/wine/programs/fsutil/resources.h

Source group: `group-020366-909c3fa1adf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/fsutil/Makefile.in`
- **Purpose**: Build definition for Wine’s `fsutil` program target (`fsutil.exe`).
- **Important symbols/configuration**:
  - `MODULE = fsutil.exe`
  - `IMPORTS = user32` (links to `user32` APIs)
  - `EXTRADLLFLAGS = -mconsole -municode` (console subsystem + Unicode entrypoint expectations)
  - `SOURCES = fsutil.mc main.c` (message compiler resource + implementation)
- **Dependencies**: Wine build system conventions (`Makefile.in` variables), Windows user32 import, message resource generation from `.mc`.
- **Integration role**: Declares how this utility is compiled and linked into Wine’s programs set; connects source/resource files into one executable.
- **Risks**:
  - Import set may be broader/narrower than actual runtime needs (possible maintenance drift).
  - Build behavior depends on correct `.mc` processing pipeline.
- **Study notes**: This file is the authoritative map of module composition; useful first stop to identify entry sources and binary flags.

### `sources/gaming/wine/programs/fsutil/fsutil.mc`
- **Purpose**: Message table resource containing localized user-facing usage/help strings.
- **Important symbols/configuration**:
  - `LanguageNames=(ENU=0x409:fsutil)` defines English locale resource.
  - Message IDs:
    - `101` / `STRING_USAGE`
    - `102` / `STRING_HARDLINK_USAGE`
    - `103` / `STRING_HARDLINK_CREATE_USAGE`
- **Dependencies**: Consumed by `FormatMessageW(FORMAT_MESSAGE_FROM_HMODULE, ...)` in `main.c`; IDs must match `resources.h`.
- **Integration role**: Centralizes CLI help text, enabling formatting/localization via standard message-resource APIs instead of hardcoded strings.
- **Risks**:
  - ID mismatch with `resources.h` breaks help output.
  - Only ENU is defined; no additional locale coverage here.
- **Study notes**: Text content confirms currently supported CLI surface is minimal: `hardlink` and `hardlink create`.

### `sources/gaming/wine/programs/fsutil/main.c`
- **Purpose**: Implements `fsutil` command dispatch, console output helpers, and `hardlink create` behavior.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(fsutil)` for Wine debug logging.
  - `wmain(...)`: top-level command parser (`hardlink` only).
  - `hardlink(...)`: subcommand parser (`create` only).
  - `create_hardlink(...)`: validates arg count (`argc == 5`), calls `CreateHardLinkW(argv[3], argv[4], NULL)`.
  - Output helpers:
    - `output_write(...)`: `WriteConsoleW` first, fallback to OEM `WideCharToMultiByte + WriteFile` for redirected output.
    - `output_string(...)`: loads message resources by ID via `FormatMessageW(FORMAT_MESSAGE_FROM_HMODULE, ...)`.
    - `output_error_string(...)`: system error text via `FormatMessageW(FROM_SYSTEM | ALLOCATE_BUFFER)`.
- **Dependencies**:
  - Win32 APIs (`CreateHardLinkW`, `FormatMessageW`, console/file handles, heap/local allocators).
  - Wine debug macros (`TRACE`, `FIXME`, `debugstr_w`).
  - Resource IDs from `resources.h` and compiled `.mc` resource.
- **Integration role**: Runtime core of the utility; bridges CLI input to Win32 filesystem operation and standardized localized output.
- **Risks**:
  - Narrow command coverage; unsupported commands produce `FIXME` and generic usage.
  - `output_string` uses fixed 8192-char buffer; very long formatted messages could truncate.
  - Fallback encoding uses OEM code page, which may alter Unicode output under redirection.
- **Study notes**:
  - Argument indexing is positional and strict (`fsutil hardlink create <new> <existing>`).
  - Error-reporting path is user-visible and depends on system error localization.

### `sources/gaming/wine/programs/fsutil/resources.h`
- **Purpose**: Shared constants for message resource IDs used by code and `.mc`.
- **Important symbols/configuration**:
  - `STRING_USAGE 101`
  - `STRING_HARDLINK_USAGE 102`
  - `STRING_HARDLINK_CREATE_USAGE 103`
- **Dependencies**: Included by `main.c`; must stay synchronized with `fsutil.mc` message IDs.
- **Integration role**: Contract layer preventing magic numbers in code for resource lookups.
- **Risks**: Manual ID drift against `.mc` would cause wrong/missing messages at runtime.
- **Study notes**: Small but critical for resource binding correctness.

