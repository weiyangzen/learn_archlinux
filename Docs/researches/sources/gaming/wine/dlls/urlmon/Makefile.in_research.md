# Research: sources/gaming/wine/dlls/urlmon/Makefile.in

Source group: `group-019532-e05832e844cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/urlmon/Makefile.in`
- **Purpose**: Build recipe for `urlmon.dll` in Wine.
- **Important config/symbols**:
  - `MODULE = urlmon.dll`, `IMPORTLIB = urlmon`.
  - Broad `IMPORTS` list (`uuid`, `ole32`, `wininet`, `advapi32`, etc.) indicates COM + networking + shell/security surface.
  - `DELAYIMPORTS = advpack` (lazy-load setup/install helper DLL).
  - `SOURCES` defines core URLMON subsystems (binding, protocol handlers, download/install, security manager, URI, marshaling, resources/IDL).
  - `dlldata_EXTRADEFS` sets proxy/marshaling build flags and fixed proxy CLSID.
- **Dependencies**: OLE/COM stack, WinInet, shell utils, RPC/marshaling, setup APIs.
- **Integration role**: Assembly root for the whole URLMON runtime in Wine.
- **Risks**: Import/version drift could break COM registration or runtime behavior; delay-imported `advpack` paths need runtime coverage.
- **Study notes**: Use as module map; file list gives the subsystem boundaries.

## `sources/gaming/wine/dlls/urlmon/axinstall.c`
- **Purpose**: ActiveX distribution unit installer flow (`AsyncInstallDistributionUnit`), primarily CAB-based install.
- **Important symbols/config**:
  - `install_ctx_t` stores URI/callback/temp/install state.
  - Install type detection from extracted CAB: `.inf` preferred, fallback `.dll`/`.ocx`.
  - `install_inf_file()` supports `Setup Hooks`, `Add.Code`, and default INF install via `RunSetupCommandW`.
  - UI gate: warning dialog + countdown before install.
  - Async completion callback path via `download_to_cache(..., distunit_on_stop, ...)`.
- **Dependencies**: `advpack` (`ExtractFilesW`, `RunSetupCommandW`), URI APIs, bind status callbacks, Win32 UI.
- **Integration role**: Post-download installer invoked from URLMON API surface.
- **Risks**:
  - Assumes CAB filename extension layout when rewriting to `inf/dll/ocx`.
  - Leaves temp dir on successful DLL registration (`leave_temp = TRUE`).
  - Several unsupported/`FIXME` paths and minimal hook support.
- **Study notes**: Track control flow `AsyncInstallDistributionUnit -> download_to_cache -> distunit_on_stop -> install_file`.

## `sources/gaming/wine/dlls/urlmon/bindctx.c`
- **Purpose**: Binding-context utilities: callback registration/wrapping and async bind context creation.
- **Important symbols/config**:
  - Holder key: `_BSCB_Holder_`.
  - `BindStatusCallback` wrapper exposes `IBindStatusCallbackEx`, `IServiceProvider`, `IHttpNegotiate2`, `IAuthenticate`, `IInternetBindInfo`.
  - `RegisterBindStatusCallback` replaces/updates prior callback and can return previous.
  - `CreateAsyncBindCtx`/`CreateAsyncBindCtxEx` initialize bind options and callback registration.
- **Dependencies**: COM `IBindCtx`, callback interfaces, service-provider forwarding.
- **Integration role**: Central glue so URLMON can extend and chain client callbacks/services consistently.
- **Risks**:
  - `IAuthenticate::Authenticate` and `IInternetBindInfo::GetBindInfo` are `E_NOTIMPL`.
  - Behavior depends on wrapper detection via `IID_IBindStatusCallbackHolder`; mismatch could alter callback chaining.
- **Study notes**: Key for understanding callback/service propagation into protocol stack.

## `sources/gaming/wine/dlls/urlmon/binding.c`
- **Purpose**: Core binding engine bridging protocol sinks to `IBindStatusCallback` and exposing `IBinding`.
- **Important symbols/config**:
  - `Binding` object implements `IBinding`, `IInternetProtocolSink`, `IInternetBindInfo`, `IWinInetHttpInfo`, `IServiceProvider`.
  - State flags (`BINDING_LOCKED`, `STOPPED`, `OBJAVAIL`, `ABORTED`) and download phases (`BEFORE/DOWNLOADING/END`).
  - Storage-medium abstractions (`stgmed_buf_t`, stream/file `stgmed_obj_t`) for `IStream` or filename delivery.
  - MIME handler creation path (`get_mime_clsid`, `create_mime_object`, `IPersistMoniker_Load`).
  - Sync-mode message pump on notification window for non-async binds.
- **Dependencies**: `BindProtocol`, WinInet info passthrough, registry MIME->CLSID mapping, monikers/bind contexts.
- **Integration role**: Main orchestration layer used by `bind_to_storage` and `bind_to_object`.
- **Risks**:
  - Many `E_NOTIMPL` methods in stream and binding extras.
  - COM rule workaround in `QueryInterface` for WinInet interfaces (explicitly noted).
  - Sync loop and message-window dependence can be fragile under threading edge cases.
- **Study notes**: Focus on `start_binding()` + `report_data()` for lifecycle and completion semantics.

## `sources/gaming/wine/dlls/urlmon/bindprot.c`
- **Purpose**: Protocol aggregator/adapter (`BindProtocol`) that wraps actual protocol handlers, normalizes notifications, threading, MIME filtering, redirects.
- **Important symbols/config**:
  - Task queue (`task_header_t`) + message-only window (`WM_MK_CONTINUE`) for apartment-thread async dispatch.
  - `do_direct_notif()` decides direct vs queued callback delivery.
  - MIME verification buffering (`MIME_TEST_SIZE`) and `FindMimeFromData` fallback reporting.
  - Handler substitution path for MIME filters (`handle_mime_filter`).
  - Redirect handling with optional `IBindCallbackRedirect`.
- **Dependencies**: Underlying protocol class factory lookup, sink/bind-info/service provider chain, notification HWND infra.
- **Integration role**: Intermediary between `Binding` and protocol implementations (`http/file/ftp/gopher/...`).
- **Risks**:
  - Complex lifetime/threading across task queue and handler swapping.
  - Multiple `FIXME/E_NOTIMPL` paths (seek/suspend/resume/authenticate-adjacent).
  - Buffered read/mime sniff logic could diverge from native timing.
- **Study notes**: Understand three sink layers: real protocol -> default sink handler -> outer sink.

## `sources/gaming/wine/dlls/urlmon/download.c`
- **Purpose**: Download helper callback and high-level download APIs (`URLDownloadToFileA/W`, `download_to_cache`).
- **Important symbols/config**:
  - `DownloadBSC` wrapper callback forwards progress/stop, tracks cache filename/binding, optional stop hook.
  - Enforces `BINDF_PULLDATA | BINDF_NEEDFILE` (+ restricted flags) in `GetBindInfo`.
  - On stop: optional copy from cache to requested target file.
  - `create_default_callback()` wraps internal callback with shared wrapper logic.
- **Dependencies**: Bind context creation, moniker binding, callback wrapping from `bindctx.c`.
- **Integration role**: Simple API-layer entrypoint over core binding pipeline.
- **Risks**:
  - Limited progress status handling; unknown statuses logged as `FIXME`.
  - Copy failure logs only (`FIXME`) without robust recovery path.
- **Study notes**: Good entry file for top-down behavior from exported URLMON download API to bind pipeline.

## `sources/gaming/wine/dlls/urlmon/file.c`
- **Purpose**: `file:` protocol implementation (`IInternetProtocolEx`).
- **Important symbols/config**:
  - `FileProtocol` with optional aggregation (`outer`).
  - `StartEx` validates `URL_SCHEME_FILE`, resolves path via `CoInternetParseIUri(PARSE_PATH_FROM_URL)`, opens file, reports cache filename/mime/data/result.
  - MIME inference via extension (`find_mime_from_ext`), reports verified MIME when called from URLMON.
- **Dependencies**: URI parsing helpers, Win32 file APIs, bind info flags.
- **Integration role**: Local-file backend protocol consumed through `BindProtocol`.
- **Risks**:
  - Many methods unimplemented (`Continue/Abort/Seek/Suspend/Resume`).
  - Returns low-part size only (`ULONG size`), potential >4GB truncation behavior.
- **Study notes**: Compare with HTTP/FTP to understand minimum protocol contract URLMON expects.

## `sources/gaming/wine/dlls/urlmon/format.c`
- **Purpose**: FORMATETC enumerator utilities for bind contexts.
- **Important symbols/config**:
  - `EnumFORMATETC` implementation (`Next/Skip/Reset/Clone`).
  - Context key `_EnumFORMATETC_` used by register/revoke helpers.
  - Exports: `CreateFormatEnumerator`, `RegisterFormatEnumerator`, `RevokeFormatEnumerator`.
- **Dependencies**: COM enumeration patterns, `IBindCtx` object-parameter storage.
- **Integration role**: Support utility for data-format negotiation during binds.
- **Risks**:
  - No deep-copy of nested allocations inside `FORMATETC` (raw struct copy only), ownership assumptions matter.
- **Study notes**: Small utility, but useful when tracing `IEnumFORMATETC` expectations.

## `sources/gaming/wine/dlls/urlmon/ftp.c`
- **Purpose**: FTP protocol implementation using shared async `Protocol` base.
- **Important symbols/config**:
  - `FtpProtocol` exposes `IInternetProtocolEx`, `IInternetPriority`, `IWinInetHttpInfo` facade.
  - `open_request` uses `InternetOpenUrlW` with `INTERNET_FLAG_PASSIVE | INTERNET_FLAG_EXISTING_CONNECT`.
  - `start_downloading` fetches content length via `FtpGetFileSize`.
  - Delegates read/continue/abort/lock/unlock to shared `protocol_*` helpers.
- **Dependencies**: WinInet FTP functions, shared `Protocol` engine in URLMON.
- **Integration role**: FTP backend plugged into generic binding framework.
- **Risks**:
  - `end_request` and error handler stubbed/`E_NOTIMPL`.
  - `IWinInetHttpInfo` on FTP is interface-compatible but semantically uneven.
- **Study notes**: Demonstrates reuse of common async protocol machinery with minimal scheme-specific logic.

## `sources/gaming/wine/dlls/urlmon/gopher.c`
- **Purpose**: Gopher protocol implementation via shared `Protocol` base.
- **Important symbols/config**:
  - `GopherProtocol` implements `IInternetProtocol` + `IInternetPriority`.
  - `open_request` uses `InternetOpenUrlW`; most operations are delegated to generic `protocol_*`.
- **Dependencies**: WinInet + shared protocol runtime.
- **Integration role**: Legacy scheme backend in URLMON handler set.
- **Risks**:
  - `end_request` and error handling are stubs; seek/suspend/resume unimplemented.
- **Study notes**: Minimal adapter; good reference for lowest-complexity protocol integration.

## `sources/gaming/wine/dlls/urlmon/http.c`
- **Purpose**: HTTP/HTTPS protocol implementation with auth/security negotiation and redirect/error handling.
- **Important symbols/config**:
  - `HttpProtocol` fields: `https`, `IHttpNegotiate*`, assembled headers.
  - Request setup: `InternetConnectW` + `HttpOpenRequestW`, accepts bind-provided MIME list and verbs (`GET/POST/PUT/custom`).
  - Negotiation hooks: `IHttpNegotiate::BeginningTransaction/OnResponse`, optional `IHttpNegotiate2::GetRootSecurityId`.
  - Security/error path: `handle_http_error()` consults `IHttpSecurity`, `IWindowForBindingUI`, and `InternetErrorDlg`; may retry (`RPC_E_RETRY`).
  - MIME/content-length extraction from headers; redirect behavior tied to bind options.
- **Dependencies**: WinInet HTTP stack, bind-info strings/options, security/service-provider interfaces.
- **Integration role**: Primary network transport for URLMON.
- **Risks**:
  - Complex retry/security flow; subtle behavioral parity risks with native.
  - Several documented `FIXME` gaps (security-id handling, some errors).
  - Mixed ANSI/Wide call usage (`HttpQueryInfoA` in one method) may be intentional but worth validating.
- **Study notes**: Trace `HttpProtocol_open_request -> send_http_request -> start_downloading` plus `handle_http_error` loop.

## `sources/gaming/wine/dlls/urlmon/internet.c`
- **Purpose**: URL helper APIs and Internet Feature Control logic.
- **Important symbols/config**:
  - Implements `CoInternetParseUrl`, `CoInternetCombineUrl`, `CoInternetCompareUrl`, `CoInternetQueryInfo`.
  - Parser actions often delegate to `IInternetProtocolInfo`, with Shlwapi fallbacks.
  - Process feature table indexed by `INTERNETFEATURELIST`; defaults + registry-backed overrides under `FeatureControl`.
  - Feature APIs: `CoInternetSetFeatureEnabled`, `CoInternetIsFeatureEnabled`, URL/security-manager-aware variants.
- **Dependencies**: Registry (`HKCU/HKLM` FeatureControl), `IInternetSecurityManager`, protocol-info providers, Shlwapi URL helpers.
- **Integration role**: Cross-cutting policy/utilities used by protocols and higher URLMON consumers.
- **Risks**:
  - Several unsupported flag paths return `E_NOTIMPL`.
  - Feature semantics depend on registry loading and process-name matching; subtle deployment differences possible.
- **Study notes**: Keep mapping between `INTERNETFEATURELIST` index and `process_feature_controls[]` synchronized; this is explicitly critical.

