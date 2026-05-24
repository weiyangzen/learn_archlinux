# Research: sources/gaming/wine/programs/whoami/Makefile.in

Source group: `group-020441-58c9b05704e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/whoami/Makefile.in`
- **Purpose**: Build definition for Wine’s `whoami` program target.
- **Important symbols/configuration**:
  - `MODULE = whoami.exe`: emits a Windows-style console executable.
  - `IMPORTS = secur32 advapi32`: links security/account APIs used by implementation.
  - `EXTRADLLFLAGS = -mconsole -municode`: console subsystem + Unicode entrypoint/CRT behavior.
  - `SOURCES = main.c`: single translation unit.
- **Dependencies**:
  - Build-time Wine program infrastructure.
  - Runtime Win32 security APIs via imported DLLs.
- **Integration role**:
  - Declares this utility as a Wine program under `programs/whoami`, wired as a standalone executable.
- **Risks**:
  - Minimal build surface, but tightly coupled to `main.c` API usage; missing imports would fail link/runtime.
- **Study notes**:
  - Good anchor for tracing why `wmain` is used (`-municode`) and why security/token APIs are available (`secur32`/`advapi32`).

### `sources/gaming/wine/programs/whoami/main.c`
- **Purpose**: Implements a partial `whoami` command for Wine, including username/SID/logon SID output and limited formatting (`table`, `list`, `csv`).
- **Important symbols/configuration**:
  - `enum format { FORMAT_TABLE, FORMAT_LIST, FORMAT_CSV }`: output modes.
  - `output_write(...)`: Unicode console write with redirected-output fallback to OEM codepage via `WriteFile`.
  - `get_user_name(...)`: wrapper over `GetUserNameExW` with size-probe allocation pattern.
  - `get_token(...)`, `get_process_sid(...)`, `get_logon_sid(...)`: token/SID extraction helpers.
  - Command handlers: `simple(...)`, `logon_id(...)`, `user(...)`.
  - `wmain(...)`:
    - Parses switches `/upn`, `/fqdn`, `/logonid`, `/user`, `/groups`, `/claims`, `/priv`, `/all`, `/fo`, `/nh`, `/?`.
    - Enforces mutual-exclusion/syntax constraints.
    - Only fully handles default, `/upn`, `/fqdn`, `/logonid`, and `/user`; others end in `FIXME("stub")`.
- **Dependencies**:
  - Win32/SSPI/security APIs: `GetUserNameExW`, `OpenProcessToken`, `GetTokenInformation`, `ConvertSidToStringSidW`, `CopySid`, etc.
  - Wine debug/log macros (`WINE_DEFAULT_DEBUG_CHANNEL`, `ERR`, `FIXME`).
  - C runtime allocation (`malloc/free`) plus `LocalFree` for SID strings.
- **Integration role**:
  - User-facing CLI utility in Wine’s program set; mirrors part of Windows `whoami` behavior for scripts/tools expecting this command.
- **Risks**:
  - `get_token()` allocates fixed-size buffer (`sizeof(DWORD)*256`) and does not retry on `ERROR_INSUFFICIENT_BUFFER`; may fail for larger token info.
  - Some error paths leak memory/handles:
    - `get_token()`: if `GetTokenInformation` fails, allocated `ret` is not freed.
    - `logon_id()`/`user()`: on `ConvertSidToStringSidW` failure, allocated SID/name not freed before return.
  - `/upn` and `/fqdn` documented in code comments as currently not implemented effectively (expected failures).
  - Large portions of option surface (`/groups`, `/claims`, `/priv`, `/all` combinations beyond user-only) are stubbed.
- **Study notes**:
  - CLI validation logic is strict and worth reusing when completing stubs.
  - Output behavior explicitly handles redirected stdout, which is important for compatibility in pipelines.
  - Next implementation work should likely start with robust token-buffer sizing and filling out `/groups`/`/priv` paths to reduce stub surface.

