# Research: sources/gaming/wine/programs/klist/resources.h

Source group: `group-020374-82d6cd3da499`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/klist/Makefile.in`
- **Purpose:** Build definition for Wine’s `klist.exe` utility.
- **Important symbols/config:**  
  - `MODULE = klist.exe`  
  - `IMPORTS = secur32 advapi32 user32` (links to security/token/LSA and basic Win32 APIs)  
  - `EXTRADLLFLAGS = -mconsole -municode` (console app with Unicode entrypoint)  
  - `SOURCES = klist.rc main.c`
- **Dependencies:** Wine build system + imported DLL APIs.
- **Integration role:** Wires the executable and resource/source compilation into Wine’s program tree.
- **Risks:** Import list may drift from real usage (e.g., extra/unused imports), but low functional risk.
- **Study notes:** Confirms this is a CLI tool with localized string resources and Unicode-first behavior.

### `sources/gaming/wine/programs/klist/klist.rc`
- **Purpose:** String-table resources for user-facing CLI text.
- **Important symbols/config:** `STRING_USAGE`, `STRING_UNKNOWN_ERROR`, field labels (`START_TIME`, `END_TIME`, etc.); `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`; `#pragma makedep po` for translation pipeline.
- **Dependencies:** `resources.h` ID mapping; loaded at runtime via `LoadStringW`.
- **Integration role:** Keeps text out of code and supports localization flow.
- **Risks:** English-only defaults; any mismatch with `resources.h` IDs breaks messages silently/falls back poorly.
- **Study notes:** Usage text advertises `tickets | tgt | purge | get [spn]`, matching command parser in `main.c`.

### `sources/gaming/wine/programs/klist/main.c`
- **Purpose:** Implements `klist` command behavior, primarily Kerberos ticket cache listing (`tickets`).
- **Important symbols/config:**
  - `WINE_DEFAULT_DEBUG_CHANNEL(klist)` for Wine diagnostics.
  - `load_resource()` fetches localized strings into static `msg_buf`.
  - `get_etype_text()` maps Kerberos encryption type constants to display names.
  - `get_process_logon_id()` extracts `AuthenticationId` from current process token.
  - `format_dates_and_times()` converts FILETIME values to localized date/time strings.
  - `tickets()` performs LSA Kerberos package query via:
    - `LsaConnectUntrusted`
    - `LsaLookupAuthenticationPackage(MICROSOFT_KERBEROS_NAME_A)`
    - `LsaCallAuthenticationPackage(KerbQueryTicketCacheExMessage)`
  - `tgt()`, `purge()`, `get()` are stubs (`FIXME("stub")`).
  - `wmain()` dispatches subcommands; default/no-arg path runs `tickets()`.
- **Dependencies:** Win32 (`windows.h`), LSA/Kerberos (`ntsecapi.h`, `ntstatus.h`), Wine debug infra, resource IDs.
- **Integration role:** User-facing inspection tool for current logon Kerberos cache in Wine environment; mirrors Windows-style `klist` surface area partially.
- **Risks:**
  - **Memory leaks:** `format_dates_and_times()` allocates date strings per ticket and never frees.
  - **Handle leak:** token handle from `OpenProcessToken` is never `CloseHandle`’d.
  - **Error-path cleanup gaps:** early returns after successful LSA connect/lookup can leave resources open.
  - **Unchecked API results:** date/time conversion/formatting and `LoadStringW` return values not validated.
  - **Behavior mismatch:** usage implies broader functionality, but `tgt/purge/get` are not implemented.
- **Study notes:** Core implemented path is read-only ticket enumeration; code is good for tracing Wine’s LSA/Kerberos interop surface and output formatting conventions.

### `sources/gaming/wine/programs/klist/resources.h`
- **Purpose:** Central numeric IDs for resource strings used by `.rc` and C code.
- **Important symbols/config:** `STRING_USAGE`..`STRING_CLIENT` (`1000`–`1010`).
- **Dependencies:** Included by both `klist.rc` and `main.c`.
- **Integration role:** Contract layer preventing hardcoded string IDs in code/resource files.
- **Risks:** ID collisions or edits without synchronized `.rc` changes can break message lookup.
- **Study notes:** Small, stable mapping; straightforward extension point when new CLI text is added.

