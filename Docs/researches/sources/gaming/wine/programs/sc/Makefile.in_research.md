# Research: sources/gaming/wine/programs/sc/Makefile.in

Source group: `group-020411-67c220844ed4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/sc/Makefile.in`
- **Purpose**
  - Build definition for Wine’s `sc` utility executable (`sc.exe`), which emulates Windows Service Control CLI behavior.
- **Important symbols/configuration**
  - `MODULE = sc.exe`: output binary name.
  - `IMPORTS = advapi32`: links against service-control APIs from `advapi32`.
  - `EXTRADLLFLAGS = -mconsole -municode`: console subsystem + Unicode entrypoint expectations.
  - `SOURCES = sc.c`: single-source implementation.
- **Dependencies**
  - Wine build system conventions (`MODULE`, `IMPORTS`, `SOURCES`).
  - Windows API import layer (`advapi32`) for SCM/service operations.
- **Integration role**
  - Registers this program in Wine’s `programs` tree as the command-line service-management frontend.
- **Risks / constraints**
  - Single source file means functionality concentration; build-level feature toggles are minimal.
  - Unicode/console flags imply behavior assumptions for argument parsing and output format.
- **Study notes**
  - Useful anchor for locating runtime behavior quickly: only `sc.c` matters for logic.

### `sources/gaming/wine/programs/sc/sc.c`
- **Purpose**
  - Implements `sc` command handling for core service operations: `create`, `description`, `failure`, `delete`, `start`, `stop`, `query`, and stubbed `sdset`.
- **Important symbols/configuration**
  - `wmain(...)`: command dispatcher and lifecycle (open SCM, run command, close handles, return Win32 error code).
  - `parse_string_param(...)`: supports `key=value` and `key= value` style parsing.
  - `struct create_params` + `parse_create_params(...)`: maps CLI options to `CreateServiceW` parameters with defaults:
    - type default `SERVICE_WIN32_OWN_PROCESS`
    - start default `SERVICE_DEMAND_START`
    - error default `SERVICE_ERROR_NORMAL`
    - requires `binpath`.
  - `parse_failure_actions(...)` / `parse_failure_params(...)`: parse failure-action DSL (`actions=...`) into `SERVICE_FAILURE_ACTIONSW`.
  - `query_service(...)`: prints service status fields and stringifies type/state via helpers.
  - Logging channels/macros: `WINE_DEFAULT_DEBUG_CHANNEL(sc)`, `WINE_ERR`, `WINE_FIXME`, `WINE_MESSAGE`.
- **Dependencies**
  - Win32 service APIs: `OpenSCManagerW`, `OpenServiceW`, `CreateServiceW`, `ChangeServiceConfig2W`, `DeleteService`, `StartServiceW`, `ControlService`, `QueryServiceStatus`.
  - Headers/libs: `windows.h`, `winsvc.h`, CRT (`stdio`, `stdlib`, `string`), Wine debug infrastructure.
  - Memory helpers: `wcsdup`, `malloc/free`, `wcstol`, wide-string comparisons.
- **Integration role**
  - CLI shim between user commands and Wine’s SCM implementation, returning Windows-style error codes for script/tool compatibility.
  - Provides partial compatibility surface; unsupported features are explicitly stubbed (`server` arg, `sdset`, `tag` handling warning).
- **Risks / behavior gaps**
  - **Parsing leniency/silent fallback**: unknown values for `type/start/error` are ignored without hard failure.
  - **Failure actions parser assumptions**: delimiter/count logic (`/`-based pairs) can mis-handle malformed input; no strict validation of pair completeness.
  - **Compatibility gaps**: remote server syntax (`\\server`) rejected; `sdset` fakes success; `tag=yes` flagged unsupported.
  - **Output scope**: `query_service` uses `QueryServiceStatus` (not extended status), so less detail than modern Windows tooling.
- **Study notes**
  - Start analysis from `wmain` branches; each branch is mostly thin wrapper around one Win32 API path.
  - For behavior parity work, highest-yield areas are parameter validation and unsupported command paths (`sdset`, remote server).

