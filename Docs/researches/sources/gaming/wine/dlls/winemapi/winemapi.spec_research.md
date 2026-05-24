# Research: sources/gaming/wine/dlls/winemapi/winemapi.spec

Source group: `group-019750-318caca744db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winemapi/Makefile.in`
- **Purpose**: Build recipe for Wine’s `winemapi.dll` module.
- **Important configuration**:
  - `MODULE = winemapi.dll`
  - `IMPORTS = shlwapi shell32 mapi32`
  - `SOURCES = main.c sendmail.c`
- **Dependencies**:
  - Links against Wine/Win32-facing helper DLLs (`shlwapi`, `shell32`) plus `mapi32` APIs.
- **Integration role**:
  - Declares the full compilation unit set for this DLL and import table used by runtime code paths (URL escaping, shell execution, MAPI memory APIs).
- **Risks / notes**:
  - Very small module surface; behavior is almost entirely in `main.c` and `sendmail.c`.
  - Any missing import required by future code changes will fail at build/link stage.

## `sources/gaming/wine/dlls/winemapi/main.c`
- **Purpose**: Implements core MAPI entry points for Wine, mostly as stubs except basic logon/logoff and name resolution.
- **Important symbols**:
  - Exported functions: `MAPIAddress`, `MAPIDeleteMail`, `MAPIDetails`, `MAPIFindNext`, `MAPILogon`, `MAPILogoff`, `MAPIReadMail`, `MAPIResolveName`, `MAPISaveMail`.
  - `WINE_DEFAULT_DEBUG_CHANNEL(winemapi)` for trace/fixme logging.
- **Behavior highlights**:
  - Most APIs return `MAPI_E_NOT_SUPPORTED`.
  - `MAPILogon` sets `*session = 1` if non-null and returns `SUCCESS_SUCCESS` (synthetic session).
  - `MAPILogoff` always returns success.
  - `MAPIResolveName` allocates one `MapiRecipDesc` plus `"SMTP:" + name`, sets:
    - `ulRecipClass = MAPI_TO`
    - `lpszName` to raw name
    - `lpszAddress` to SMTP-prefixed address
- **Dependencies**:
  - Uses MAPI allocation (`MAPIAllocateBuffer`) and Win32/Wine debug/runtime headers.
- **Integration role**:
  - Provides compatibility-level MAPI surface so apps can proceed through minimal flows, especially send mail paths that rely on resolved recipient format.
- **Risks / study notes**:
  - Large unimplemented API area; apps expecting full mailbox/message operations will fail.
  - Dummy session handle may satisfy callers that only check success, but can mask missing backend state.
  - `MAPIResolveName` is simplistic (no address book lookup, no validation beyond non-empty string).

## `sources/gaming/wine/dlls/winemapi/sendmail.c`
- **Purpose**: Implements `MAPISendMail` using Linux desktop mail tooling, with fallback strategy.
- **Important symbols / flow**:
  - Helpers: `strdupAtoW`, `add_argument`, `add_target`, `add_file`, `is_non_empty`, `escape_string`.
  - Primary path: `send_mail_xdg()` builds argv for `xdg-email`, including recipients/cc/bcc/subject/body and `--attach` entries (Windows path translated via `wine_get_unix_file_name`).
  - Fallback path: `send_mail_winebrowser()` builds escaped `mailto:` URL and invokes `winebrowser.exe` via `ShellExecuteA`.
  - Public APIs:
    - `MAPISendMail(...)`: validate message/recipient pointer, try `xdg-email`, fallback to winebrowser mailto.
    - `MAPISendDocuments(...)`: stub (`MAPI_E_NOT_SUPPORTED`).
- **Dependencies**:
  - Win32 APIs: `MultiByteToWideChar`, `HeapAlloc/HeapFree`, `ShellExecuteA`, `UrlEscapeA`.
  - Wine internals: `__wine_unix_spawnvp`, `wine_get_unix_file_name`.
  - Desktop dependency: `xdg-email` availability for preferred path.
- **Integration role**:
  - This is the only substantive feature implementation in the DLL: enables “send email via default client” behavior for Windows apps on Wine.
- **Risks / study notes**:
  - Name-resolution-only recipients (no `lpszAddress`) are not supported (`FIXME` path).
  - `mailto` fallback ignores attachments entirely.
  - Behavior depends on host environment (`xdg-email` presence/configured handlers, browser/mail app integration).
  - Input sanitation relies on URL escaping and argument-vector spawning (no shell string concatenation in xdg path, which is safer).

## `sources/gaming/wine/dlls/winemapi/winemapi.spec`
- **Purpose**: Declares exported stdcall symbols and signatures for `winemapi.dll`.
- **Important symbols/configuration**:
  - Exports all implemented entry points, including stubs and send APIs:
    - `MAPIAddress`, `MAPIDeleteMail`, `MAPIDetails`, `MAPIFindNext`, `MAPILogon`, `MAPILogoff`, `MAPIReadMail`, `MAPIResolveName`, `MAPISaveMail`, `MAPISendDocuments`, `MAPISendMail`.
- **Dependencies**:
  - Must stay synchronized with C implementations and calling conventions.
- **Integration role**:
  - ABI contract layer between Windows applications and Wine’s `winemapi` implementation.
- **Risks / study notes**:
  - Signature drift between `.spec` and function definitions would cause runtime call/stack issues.
  - Export presence does not imply full functionality; many functions intentionally stub to `MAPI_E_NOT_SUPPORTED`.

