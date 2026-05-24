# Research: sources/gaming/wine/dlls/wtsapi32/wtsapi32.spec

Source group: `group-019851-b04364fa0209`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wtsapi32/Makefile.in`
- **Purpose**: Build definition for Wine’s `wtsapi32.dll` implementation.
- **Important configuration**:
  - `MODULE = wtsapi32.dll`
  - `IMPORTLIB = wtsapi32` (import library name)
  - `IMPORTS = advapi32` (runtime dependency for token/security APIs used in code)
  - `SOURCES = wtsapi32.c` (single translation unit)
- **Dependencies**: Minimal explicit link-time dependency (`advapi32`), with additional APIs coming from core Wine/NTDLL layers via headers and Wine build system defaults.
- **Integration role**: Registers this DLL as the Wine-side provider of Windows Terminal Services (`WTS*`) APIs.
- **Risks**:
  - Single-source structure concentrates many APIs in one file, increasing stub density and maintenance coupling.
- **Study notes**:
  - Track whether additional import libs are needed as stubbed APIs become real implementations (e.g., RPC/session management backends).

### `sources/gaming/wine/dlls/wtsapi32/wtsapi32.c`
- **Purpose**: Implements (mostly partially) the `WTS*` API surface for session/process/query operations.
- **Important symbols/behavior**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(wtsapi)` with heavy `FIXME`/`TRACE` logging.
  - Real-ish implementations:
    - `WTSEnumerateProcessesExW`: uses `NtQuerySystemInformation(SystemProcessInformation)`, builds `WTS_PROCESS_INFOW[]`, copies process names/SIDs.
    - `WTSEnumerateProcessesW`: validates `reserved/version`, forwards to ExW.
    - `WTSEnumerateSessionsW`: semi-stub returning one active `"Console"` session for current process session.
    - `WTSEnumerateSessionsA`: converts W result to ANSI and allocates packed output buffer.
    - `WTSQuerySessionInformationW/A`: supports selected classes (`WTSConnectState`, `WTSClientProtocolType`, `WTSUserName`, `WTSDomainName`, partial `WTSSessionInfo`), ANSI wrapper converts from W.
    - `WTSFreeMemory`, `WTSFreeMemoryExA/W`: plain `free`.
    - `WTSQueryUserToken`: duplicates current process token (semi-stub).
  - Large number of APIs are stubs returning `FALSE`/`NULL` or sometimes `TRUE` without real behavior.
- **Dependencies**:
  - NT/native: `NtQuerySystemInformation`, `RtlNtStatusToDosError`, NTSTATUS constants.
  - Win32/security: `OpenProcess`, `OpenProcessToken`, `GetTokenInformation`, `GetLengthSid`, `DuplicateHandle`, `GetCurrentProcessToken`.
  - Identity/session helpers: `GetUserNameW`, `GetComputerNameW`, `ProcessIdToSessionId`.
  - NLS conversion: `WideCharToMultiByte`.
- **Integration role**:
  - Provides enough `wtsapi32` behavior for apps that query basic session/process/user info.
  - Acts as compatibility shim with many placeholders for full Terminal Services/Remote Desktop semantics.
- **Risks**:
  - **Behavioral mismatch**: many stubs return success (`TRUE`) despite no action (`WTSConnectSession*`, `WTSDisconnectSession`, notification registration), which can mislead callers.
  - **Parameter handling gaps**: server/session filters often ignored; `level` handling limited.
  - **Security/accuracy gap**: `WTSQueryUserToken` returns current process token, not target session token.
  - **Potential robustness issue**: `WTSEnumerateProcessesExW` calls `GetTokenInformation` into fixed buffer and proceeds to `GetLengthSid` without checking success path explicitly.
  - **Partial data contract**: `WTSSessionInfo` intentionally incomplete; many info classes unimplemented.
- **Study notes**:
  - Compare with Windows API contracts for exact error codes and memory layout expectations.
  - Validate all allocation/free conventions against caller usage (`WTSFreeMemoryEx*` type-aware semantics are ignored).
  - Prioritize replacing “success stubs” with accurate failure codes where behavior is not implemented.

### `sources/gaming/wine/dlls/wtsapi32/wtsapi32.spec`
- **Purpose**: Export table/spec file defining `wtsapi32.dll` ABI (stdcall signatures and stub markers).
- **Important symbols/configuration**:
  - Exports broad WTS API set: session/process enumeration, query APIs, virtual channels, messaging, user config, remote control, notifications.
  - `@ stub WTSSetSessionInformationA/W` explicitly marked unimplemented.
  - Most other entries are `@ stdcall ...` and expected to resolve to C functions in `wtsapi32.c`.
- **Dependencies**:
  - Tied to Wine loader/PE export generation; signature correctness is critical for calling conventions and stack cleanup.
- **Integration role**:
  - Contract layer between Windows binaries and Wine implementation; defines what apps can import dynamically or at load time.
- **Risks**:
  - ABI drift risk if function prototypes in C and `.spec` diverge.
  - Exported-but-stubbed functions may satisfy linking but fail at runtime in app-specific flows.
- **Study notes**:
  - Cross-check this spec against current Windows SDK headers for missing exports/ordinal differences.
  - Audit test coverage per exported function to detect silent compatibility regressions.

