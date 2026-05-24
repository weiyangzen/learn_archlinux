# Research: sources/gaming/wine/programs/wmic/Makefile.in

Source group: `group-020465-f265f268550c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/wmic/Makefile.in`
- **Purpose:** Build recipe for Wine’s `wmic.exe` program.
- **Important symbols/configuration:** `MODULE = wmic.exe`; `SOURCES = main.c wmic.rc`; `EXTRADLLFLAGS = -mconsole -municode` (console Unicode app).
- **Dependencies:** Links against `oleaut32`, `ole32`, `user32`, `shell32`.
- **Integration role:** Declares this tool as a Wine program module and wires C source plus resource strings into the binary.
- **Risks:** Import list and Unicode/console flags are critical; mismatches can break COM/WMI behavior or output encoding.
- **Study notes:** This file is minimal; runtime behavior is entirely driven by `main.c` and string resources in `wmic.rc`.

## `sources/gaming/wine/programs/wmic/main.c`
- **Purpose:** Implements a partial WMIC CLI in Wine: parse commands, map aliases/classes, run WMI queries via COM, and print tabular output.
- **Important symbols/configuration:** `alias_map` + `find_class()`; `process_args()` command dispatcher; `query_prop()` COM/WMI pipeline; `process_property_list()` validation; `convert_to_bstr()` variant normalization (including `VT_ARRAY|VT_BSTR` formatting); `output_*()` helpers with BOM-on-file behavior.
- **Dependencies:** Windows/COM/WMI APIs (`IWbemLocator`, `IWbemServices`, `IEnumWbemClassObject`, `VariantChangeType`, `SafeArray*`), Wine debug macros, `CommandLineToArgvW`, resource string IDs from `wmic.h`/`wmic.rc`.
- **Integration role:** Core executable logic for `wmic.exe`; consumes localized error/help strings from resources and relies on build imports from `Makefile.in`.
- **Risks:** Uses `wcscat` into `stripped` with size based only on sum of argv lengths (no explicit extra space for inserted commas) and no bounds checks; global output BOM state is static and simplistic; many WMIC commands/switches are stubbed (`FIXME`) so compatibility is intentionally incomplete; error handling often checks `hr == S_OK` rather than generic `SUCCEEDED`, potentially brittle for non-`S_OK` success codes.
- **Study notes:** Two operation modes exist: interactive prompt (`wmic:root\cli>`) when no args, and direct command mode otherwise. Supported pattern is mainly `ALIAS|path CLASS get PROP[,PROP2...]`.

## `sources/gaming/wine/programs/wmic/wmic.h`
- **Purpose:** Shared header defining resource string IDs used by runtime error/help output.
- **Important symbols/configuration:** `STRING_COMMAND_NOT_SUPPORTED` through `STRING_HELP` (IDs `101`–`106`).
- **Dependencies:** Includes `<windef.h>`; consumed by both C code and RC file.
- **Integration role:** Stable contract between `LoadStringW()` calls in `main.c` and `STRINGTABLE` entries in `wmic.rc`.
- **Risks:** ID drift between header and RC breaks user-facing diagnostics.
- **Study notes:** No behavior here; this is purely message-key plumbing.

## `sources/gaming/wine/programs/wmic/wmic.rc`
- **Purpose:** Defines English string resources for CLI diagnostics and usage help.
- **Important symbols/configuration:** `STRINGTABLE` entries bound to IDs in `wmic.h`; `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`; `#pragma makedep po` for translation dependency handling in Wine build flow.
- **Dependencies:** Requires `wmic.h` constants.
- **Integration role:** Provides text for `output_error()` (`LoadStringW` + `fwprintf`) in `main.c`.
- **Risks:** Text/ID mismatch would surface wrong or missing errors; currently only English default resources shown.
- **Study notes:** Messages confirm scope: unsupported-command handling, alias/path/query validation, and minimal usage example.

