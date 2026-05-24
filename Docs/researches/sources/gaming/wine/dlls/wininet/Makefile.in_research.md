# Research: sources/gaming/wine/dlls/wininet/Makefile.in

Source group: `group-019776-5ac6070063bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wininet/Makefile.in`
- **Purpose:** Build recipe for `wininet.dll` in Wine.
- **Important symbols/configuration:**  
  `MODULE=wininet.dll`, `IMPORTLIB=wininet`, internal define `_WININET_INTERNAL_`, version metadata (`8,00,7601,17601`), and source list (`cookie.c`, `dialogs.c`, `ftp.c`, `gopher.c`, `http.c`, etc.).
- **Dependencies:** Links against `mpr`, `shlwapi`, `shell32`, `user32`, `ws2_32`, `advapi32`, and zlib; delay-loads `secur32`, `crypt32`, `cryptui`, `dhcpcsvc`, `iphlpapi`.
- **Integration role:** Declares compilation/link boundaries for all WinINet protocol and support units in this directory.
- **Risks:** Delay-imported security/network DLLs can shift failures to runtime; build config tightly couples protocol features to imported system libs.
- **Study notes:** Use this file first to map protocol coverage and external API surface before deep-diving C files.

## `sources/gaming/wine/dlls/wininet/cookie.c`
- **Purpose:** Implements WinINet cookie storage/retrieval, including in-memory domain/path indexing and persistence via URL cache.
- **Important symbols/configuration:**  
  `cookie_t`, `cookie_container_t`, `cookie_domain_t`; global `domain_list`; global lock `cookie_cs`; key helpers `get_cookie_domain`, `get_cookie_container`, `load_persistent_cookie`, `save_persistent_cookie`, `set_cookie`, `get_cookie`.
- **Dependencies:** WinINet URL/cache APIs (`RetrieveUrlCacheEntryStreamW`, `CreateUrlCacheEntryW`, `CommitUrlCacheEntryW`, etc.), URL parsing (`InternetCrackUrlW`), time conversion, username lookup, and Wine list/debug infrastructure from `internet.h`.
- **Integration role:** Backs exported APIs `InternetGetCookie*`, `InternetSetCookie*`, `IsDomainLegalCookieDomainW`, and HTTP header generation via `get_cookie_header`; called by other WinINet HTTP path logic.
- **Risks:**  
  Memory growth is explicitly acknowledged (`FIXME`); no eviction policy.  
  Cookie attribute support is partial (`secure`, `version`, per-site decisions mostly stubbed).  
  Parsing/persistence format is legacy/plain-text and fragile to malformed data.  
  Mixed handling of size units in retrieval paths is subtle and worth compatibility verification.
- **Study notes:** Focus on domain tree semantics (parent traversal + path prefix matching), HTTPOnly enforcement rules, and persistence lifecycle (`load` before mutate/read, `save` on persistent updates).

## `sources/gaming/wine/dlls/wininet/dialogs.c`
- **Purpose:** Implements WinINet UI flows for authentication prompts and certificate/error dialogs.
- **Important symbols/configuration:**  
  `WININET_ErrorDlgParams`; dialog procedures `WININET_ProxyPasswordDialog`, `WININET_PasswordDialog`, `WININET_InvalidCertificateDialog`; main dispatcher `InternetErrorDlg`.
- **Dependencies:** Win32 UI (`DialogBoxParamW`, controls, resources), HTTP header querying (`HttpQueryInfoW`), password cache APIs (`WNetCachePassword`, `WNetGetCachedPassword`), certificate UI (`CryptUIDlgViewCertificateW`, `CertCreateCertificateContext`).
- **Integration role:** Bridges transport-layer/auth/cert errors to interactive user decisions and updates request/session security/auth fields.
- **Risks:**  
  Many error cases are TODO/stubbed (`FIXME`) and default to cancel/success paths.  
  Password storage uses old WNet cache behavior and realm parsing assumptions (basic auth formatting).  
  Security-flag mutation on cert warnings can weaken TLS validation if user accepts prompts.
- **Study notes:** Trace `InternetErrorDlg` switch branches by `dwError` and `dwFlags`; verify how `clear_auth`, session credentials, and `security_flags` propagate into retry behavior.

## `sources/gaming/wine/dlls/wininet/ftp.c`
- **Purpose:** Core FTP implementation for WinINet: session connect/login, file transfer, directory operations, listing, and command channel handling.
- **Important symbols/configuration:**  
  Core objects: `ftp_session_t`, `ftp_file_t`, `WININETFTPFINDNEXTW`.  
  Command enum/table `FTP_COMMAND` / `szFtpCommands`.  
  Transfer controls: `FTP_CONDITION_MASK`, active/passive routing (`FTP_SendPortOrPasv`).  
  Async task wrappers for most public APIs (`FtpPutFileW`, `FtpOpenFileW`, `FtpFindFirstFileW`, etc.).
- **Dependencies:** Winsock/socket helpers (`sock_send`, `sock_recv`, `create_connect_socket`), WinINet object/callback framework (`alloc_object`, `alloc_async_task`, `INTERNET_SendCallback`), registry for anonymous FTP password fallback, path matching via `shlwapi`.
- **Integration role:** Provides exported FTP WinINet APIs (`FtpPutFile*`, `FtpGetFile*`, `FtpOpenFile*`, `FtpFindFirstFile*`, `FtpCommand*`, etc.) and implements WinINet handle/vtable behavior for FTP session/file/find handles.
- **Risks:**  
  Legacy protocol behavior: IPv4-centric `PORT/PASV`, no modern `EPSV/EPRT`/IPv6 handling in shown paths.  
  Directory listing parsing is heuristic (`UNIX`/`NT` styles), brittle across server variants; EPLF unsupported.  
  `download_in_progress` enforces single active transfer per session (can block concurrency).  
  Several APIs remain stubbed/partial (`FtpGetFileSize`, `FtpCommand` with `fExpectResponse=TRUE`).
- **Study notes:** Start from `FTP_Connect` -> `FTP_ConnectToHost` for lifecycle, then follow a single transfer path (`FtpGetFileW` or `FtpOpenFileW`) including callbacks, data socket negotiation, and final response handling.

## `sources/gaming/wine/dlls/wininet/gopher.c`
- **Purpose:** Placeholder for WinINet Gopher APIs.
- **Important symbols/configuration:** Exports `GopherCreateLocator*`, `GopherFindFirstFile*`, `GopherGetAttribute*`, `GopherGetLocatorType*`, `GopherOpenFile*`.
- **Dependencies:** Minimal (`wininet.h`, base Win32 headers, Wine debug).
- **Integration role:** Satisfies API surface/exports but does not implement protocol behavior.
- **Risks:** All functions are stubs returning failure/`NULL`; callers expecting Gopher support will fail at runtime.
- **Study notes:** Treat Gopher support as non-functional in this tree snapshot; implementation work would need protocol/session/object plumbing similar to FTP/HTTP modules.

