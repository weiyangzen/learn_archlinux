# Research: sources/gaming/wine/programs/net/Makefile.in

Source group: `group-020382-207969d3877f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/net/Makefile.in`
**Purpose**
Build definition for Wine’s `net.exe` program.

**Important symbols/configuration**
- `MODULE = net.exe`: output binary identity.
- `IMPORTS = netapi32 user32 advapi32`: links network-use APIs, general UI/runtime helpers, and Service Control Manager APIs.
- `EXTRADLLFLAGS = -mconsole -municode`: console subsystem + Unicode entrypoint expectations.
- `SOURCES = net.c net.rc`: code + string resources compiled together.

**Dependencies**
- Wine build system conventions for `Makefile.in`.
- Runtime DLL imports listed above.

**Integration role**
- Registers this command-line utility as a Wine program module and wires code/resources into one executable.

**Risks**
- Import list is broad; if APIs evolve or are stubbed in Wine, runtime behavior can degrade despite successful build.

**Study notes**
- Use this file to confirm subsystem/entrypoint assumptions before debugging argument parsing or output encoding behavior.

---

## `sources/gaming/wine/programs/net/net.c`
**Purpose**
Implements a subset of Windows `net` command behavior: `help`, `start`, `stop`, and `use` (list current network connections).

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(net)`: enables targeted Wine logging.
- Operation constants: `NET_START`, `NET_STOP`.
- Output pipeline:
  - `output_write`: tries `WriteConsoleW`, falls back to OEM `WriteFile` when redirected.
  - `output_vprintf`/`output_string`: message formatting through resource strings (`FormatMessageW` + `LoadStringW`).
  - `output_error_string`: system error text rendering.
- Command handlers:
  - `net_use`: enumerates `USE_INFO_2` via `NetUseEnum`.
  - `net_enum_services`: lists active services via `EnumServicesStatusExW`.
  - `net_service` + recursive `StopService`: start/stop service and dependent services.
- `wmain`: parses `/y` and `/n` switches globally, removes them from `argv`, dispatches subcommands.

**Dependencies**
- Win32/NT APIs from `windows.h`, `lm.h`.
- NetAPI: `NetUseEnum`, `NetApiBufferFree`.
- Service APIs: `OpenSCManagerW`, `OpenServiceW`, `StartServiceW`, `ControlService`, `EnumDependentServicesW`, `EnumServicesStatusExW`.
- Resource IDs from `resources.h` + strings in `net.rc`.

**Integration role**
- CLI façade over Wine implementations of service-control and network-use enumeration, with localized/resource-backed messaging.

**Risks**
- `net_enum_services` allocates `services` but never frees it (process-lifetime leak).
- `net_use` indexes `status[connection->ui2_status]` without bounds check; assumes status codes map exactly to resource range.
- Uses high-privilege access masks (`SC_MANAGER_ALL_ACCESS`) broadly; may fail under restricted contexts or differ from Windows expectations.
- `output_write` returns `count` that can represent chars (console path) vs bytes (file path), giving inconsistent semantics.
- Minimal command coverage vs real Windows `net` (no full `use` management, limited switch handling).

**Study notes**
- For behavior parity checks, focus on error codes/strings and access-right requirements around service operations.
- Resource-format placeholders (`%1`, `%4!u!`) are central to output correctness; validate with redirected output and non-ASCII text.

---

## `sources/gaming/wine/programs/net/net.rc`
**Purpose**
English string table for command usage, service-operation messages, and `net use` status labels.

**Important symbols/configuration**
- `#pragma makedep po`: ties resource strings to translation/dependency flow.
- `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`: default locale for bundled strings.
- Defines usage/help text, success/failure service messages, running-services header, and `use` status terms (`OK`, `Paused`, etc.).

**Dependencies**
- `resources.h` numeric IDs must stay aligned with table entries used by `net.c`.

**Integration role**
- Supplies all user-visible CLI text consumed via `LoadStringW`/`FormatMessageW`.

**Risks**
- Two entries appear syntactically inconsistent with others:
  - `STRING_NETERR "A network error occurred"`
  - `STRING_CONN "Connection is being made"`
  Missing comma after ID may be parser-sensitive and should be verified against RC compiler behavior.
- String alignment is critical: `net_use` assumes contiguous IDs from `STRING_OK` through `STRING_RECONN`.

**Study notes**
- Keep ID continuity intact when editing statuses; logic in `net.c` depends on it directly, not via explicit mapping table.

---

## `sources/gaming/wine/programs/net/resources.h`
**Purpose**
Central resource ID definitions shared between C code and RC string table.

**Important symbols/configuration**
- IDs for usage/help (`STRING_USAGE`, `STRING_START_USAGE`, `STRING_STOP_USAGE`), service lifecycle messages, `net use` headers/entries/status labels, and switch-conflict error.
- Status block is contiguous (`STRING_OK`..`STRING_RECONN`), enabling array-style lookup in `net.c`.

**Dependencies**
- Included by both `net.c` and `net.rc`.
- Must remain synchronized with actual stringtable content.

**Integration role**
- Contract layer preventing hardcoded string IDs in code; drives message loading and formatted output paths.

**Risks**
- Any ID reorder/gap in status constants can silently break `status[index]` lookup logic in `net_use`.
- Mixed indentation/tabs is harmless functionally but can obscure diff review around critical numeric IDs.

**Study notes**
- Treat this as ABI-like within the module: update IDs only with corresponding code/resource audit.

