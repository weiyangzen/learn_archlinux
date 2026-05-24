# Research: sources/gaming/wine/programs/runas/Makefile.in

Source group: `group-020408-275825a3db07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/runas/Makefile.in`

**Purpose**
- Defines Wine build metadata for the `runas` utility binary (`runas.exe`).

**Important symbols/configuration**
- `MODULE = runas.exe`: output executable name.
- `IMPORTS = kernel32 advapi32`: links against core process/runtime APIs and advanced security/logon APIs.
- `EXTRADLLFLAGS = -mconsole -municode`: builds as a Unicode console program.
- `SOURCES = runas.c`: single translation unit.

**Dependencies**
- Build-time dependency on Wine program build system conventions.
- Runtime API surface implied by imports: process/logon and base system calls.

**Integration role**
- Registers a small CLI helper under Wine’s `programs/runas`, likely intended to emulate Windows `runas` behavior at a minimal level.

**Risks**
- Very narrow import/source set suggests intentionally limited feature parity.
- Unicode console mode is explicit; any non-Unicode assumptions elsewhere would mismatch this target.

**Study notes**
- This Makefile is straightforward and useful mainly for understanding binary identity and intended API family (`advapi32` indicates logon/elevation semantics).


## FILE: `sources/gaming/wine/programs/runas/runas.c`

**Purpose**
- Implements a minimal `runas.exe` entrypoint that launches a target program via `CreateProcessWithLogonW` using `/user:user@domain.com` syntax.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(runas)`: enables channelized Wine logging (`TRACE`/`ERR`).
- `wmain(int argc, WCHAR *argv[])`: Unicode CLI entrypoint.
- Argument contract:
  - Requires at least 3 args.
  - Requires `argv[1]` to start with `L"/user:"`.
  - Expects `user@domain` form, then executes `argv[2]` as command line.
- Core call:
  - `CreateProcessWithLogonW(user, domain, NULL, 0, NULL, argv[2], 0, NULL, NULL, &si, &pi)`.

**Dependencies**
- Windows/Wine headers: `windef.h`, `winbase.h`.
- Wine debug helpers: `wine/debug.h`.
- Win32 APIs: `CreateProcessWithLogonW`, `GetLastError`, `wcschr`, `wcsncmp`.

**Integration role**
- User-facing command wrapper around `advapi32` logon-process creation.
- Serves as a compatibility shim in Wine rather than a full privilege-management tool.

**Risks**
- Parsing quirks:
  - `user = argv[1] + 6` after checking prefix length `5`; this intentionally skips `/user:` but is easy to misread.
  - Validation checks `!domain || !*domain` before `*domain++ = 0`; the `!*domain` check evaluates `'@'`, so empty domain after increment is not explicitly validated.
- Authentication behavior:
  - Password is passed as `NULL`; practical success depends on platform/API behavior and may fail in many scenarios.
- Resource handling:
  - No explicit `CloseHandle` on `pi.hProcess`/`pi.hThread` on success.
- UX/compat:
  - Only supports `user@domain` form and a single `argv[2]` command string; no richer argument forwarding.

**Study notes**
- Good example of a “minimum viable compatibility command”: validates basic syntax, logs via Wine channels, and delegates semantics to one Win32 API.
- If extending, first priorities would be robust domain parsing, password handling path, handle cleanup, and improved command-line pass-through.

