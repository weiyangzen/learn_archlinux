# Research: sources/gaming/wine/dlls/urlmon/urlmon_urlmon.idl

Source group: `group-019533-64c49e06becd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/urlmon/mimefilter.c`
- **Purpose**: Implements `FindMimeFromData` MIME sniffing and a `MimeFilter` COM object shell (`IInternetProtocol` + `IInternetProtocolSink`), though most protocol/sink methods are stubs.
- **Important symbols/config**:
  - `MimeFilter` struct with dual-interface vtables and refcount.
  - MIME detection tables: `mime_filters_any_pos` (HTML/XML scan-anywhere) and `mime_filters` (header-based signatures + fallbacks).
  - Entry points: `FindMimeFromData`, `find_mime_from_ext`, `find_mime_from_url`, `find_mime_from_buffer`.
- **Dependencies**: Win32 registry (`HKEY_CLASSES_ROOT`, `Content Type`), COM allocators (`CoTaskMemAlloc`), URLMON module lock/unlock, `urlmon_main.h`.
- **Integration role**: Central MIME classification utility used by protocol handlers (e.g., `mk.c`) and potentially binding pipeline logic.
- **Risks**:
  - `MimeFilter` protocol/sink behavior is largely `E_NOTIMPL`.
  - Heuristic quirks intentionally mirror native bugs (HTML/XML search behavior), which is compatibility-driven but non-intuitive.
  - Signature checks include direct byte-casts (alignment/endianness assumptions in some checks).
- **Study notes**: Good anchor for Wine’s “native-compatible bug behavior”; compare with `FindMimeFromData` tests and protocol reporting paths.

## FILE: `sources/gaming/wine/dlls/urlmon/mk.c`
- **Purpose**: Implements `mk:` protocol handler via `IInternetProtocolEx`, resolving monikers from `mk:@ProgID:displayname` style URIs and exposing storage as stream.
- **Important symbols/config**:
  - `MkProtocol` with inner unknown + delegating outer unknown (aggregation-aware pattern).
  - `MkProtocol_StartEx` does URI parse, MIME progress report, moniker parsing (`IParseDisplayName`), then `IMoniker_BindToStorage` to `IStream`.
  - Reports sink progress/data/result similarly to URLMON expectations.
- **Dependencies**: `CreateUri`, `FindMimeFromData`, `UrlUnescapeW`, COM (`CLSIDFromProgID`, `CoCreateInstance`), moniker APIs, bind sink APIs.
- **Integration role**: Built-in protocol registered as `mk` in URLMON class/object tables and registry metadata.
- **Risks**:
  - Partial implementation (`Continue/Abort/Suspend/Resume/Seek` not implemented).
  - Error mapping often normalized to `ERROR_INVALID_PARAMETER`, may differ from native edge cases.
  - URI path parsing assumes expected `@...:...` shape; malformed inputs may produce compatibility gaps.
- **Study notes**: Useful example of URLMON protocol wrapper around non-network COM storage resolution.

## FILE: `sources/gaming/wine/dlls/urlmon/protocol.c`
- **Purpose**: Shared protocol runtime for async/sync WinINet-backed transfers (status callbacks, sink reporting, read/continue state machine).
- **Important symbols/config**:
  - Core helpers: `protocol_start`, `protocol_continue`, `protocol_read`, `protocol_syncbinding`, `protocol_abort`, `protocol_close_connection`.
  - Status callback bridge: `internet_status_callback`.
  - Flags in `Protocol.flags` coordinate native-like semantics (`FLAG_REQUEST_COMPLETE`, `FLAG_ALL_DATA_READ`, etc.).
- **Dependencies**: WinINet (`InternetOpenW`, `InternetQueryDataAvailable`, `InternetReadFile`, callbacks), bind interfaces (`IInternetProtocolSink`, `IInternetBindInfo`), user-agent helpers.
- **Integration role**: Backbone used by concrete protocol handlers (HTTP/FTP/etc.) via `ProtocolVtbl`.
- **Risks**:
  - Complex async state transitions; race-sensitive sections are explicitly noted in comments.
  - Global `internet_session` lifetime/shared state can be brittle under unusual teardown timing.
  - Error/result reporting suppression logic (`FLAG_RESULT_REPORTED`) must match native precisely.
- **Study notes**: Read alongside `urlmon_main.h` flag comments; this file encodes most behaviorally sensitive compatibility logic.

## FILE: `sources/gaming/wine/dlls/urlmon/resource.h`
- **Purpose**: Numeric resource IDs for dialog controls and string resources.
- **Important symbols/config**: ActiveX install dialog IDs (`ID_AXINSTALL_*`), zone name/description string IDs (`IDS_SEC_ZONE*`).
- **Dependencies**: Used by `urlmon.rc` and zone manager UI/resource-loading paths.
- **Integration role**: Stable ID contract between C code and resource script.
- **Risks**: ID drift would break resource loading or control wiring.
- **Study notes**: Keep in sync with `.rc` and `.inf` textual defaults.

## FILE: `sources/gaming/wine/dlls/urlmon/sec_mgr.c`
- **Purpose**: Implements `IInternetSecurityManagerEx2` and `IInternetZoneManagerEx2`; handles URL→zone mapping, policies, security IDs, security URL normalization.
- **Important symbols/config**:
  - Zone mapping pipeline: `map_url_to_zone` / `map_uri_to_zone` / `map_security_uri_to_zone`.
  - Domain matching logic: `matches_domain_pattern`, `search_domain_for_zone`, `search_for_domain_mapping`, `get_zone_from_domains`.
  - Policy resolution: `get_action_policy` from registry `Zones\<zone>\<actionhex>`.
  - Security ID generation: `generate_security_id`.
- **Dependencies**: Registry (`ZoneMap`, `Zones`), URI APIs, protocol-info parsing (`PARSE_SECURITY_URL` / `PARSE_SECURITY_DOMAIN`), optional custom manager via `IInternetSecurityMgrSite` service.
- **Integration role**: Core security policy engine used by URLMON callers and browser-embedding components.
- **Risks**:
  - Many `Ex2`/custom-policy methods are stubs (`E_NOTIMPL`) or partial.
  - Domain wildcard/implicit matching is intricate; high compatibility-risk area.
  - Several flag arguments logged-but-ignored.
- **Study notes**: This is a high-value compatibility file; compare behavior with Windows for wildcard/domain and file-drive zone mapping edge cases.

## FILE: `sources/gaming/wine/dlls/urlmon/session.c`
- **Purpose**: URLMON session registry for protocol namespaces and MIME filters; provides `IInternetSession` and user-agent/session options APIs.
- **Important symbols/config**:
  - Global lists: `name_space_list`, `mime_filter_list` guarded by `session_cs`.
  - Registration APIs: `register_namespace`, `unregister_namespace`, `InternetSession_Register*`.
  - User-agent handling: `UrlMkGetSessionOption`, `UrlMkSetSessionOption`, `ObtainUserAgentString`, `MapBrowserEmulationModeToUserAgent`.
- **Dependencies**: COM class factories, registry lookups under `HKCR\PROTOCOLS\Handler` and `Protocols\Filter`, WinINet session updater.
- **Integration role**: Dispatch layer that maps schemes/MIME types to handlers and exposes URLMON session behavior externally.
- **Risks**:
  - `IInternetSession` object is static with nonstandard AddRef/Release semantics (intentional but surprising).
  - Registry/class factory failures collapse to `MK_E_SYNTAX` in some paths.
  - UA synthesis logic depends on version/registry heuristics and quirks behavior.
- **Study notes**: Key place for protocol extensibility and app-registered handlers.

## FILE: `sources/gaming/wine/dlls/urlmon/umon.c`
- **Purpose**: Implements `StdURLMoniker` (`IMoniker`, `IPersistStream`, `IUriContainer`) and URLMON helper APIs (URL download, navigation, moniker parsing).
- **Important symbols/config**:
  - `URLMoniker` object with URI + display string.
  - Constructors: `CreateURLMonikerEx`, `CreateURLMonikerEx2`, `CreateURLMoniker`.
  - Binding/navigating helpers: `BindAsyncMoniker`, `MkParseDisplayNameEx`, `URLDownloadToCacheFile*`, `HlinkSimpleNavigate*`.
- **Dependencies**: URI APIs, moniker binding helpers (`bind_to_storage/object`), WinINet cache APIs, ShellExecute for navigation.
- **Integration role**: Public COM/API surface many clients call directly for URL monikers and lightweight downloads.
- **Risks**:
  - Multiple moniker methods remain stubs (`IsRunning`, `ParseDisplayName`, etc.).
  - `URLDownloadToCacheFileW` buffer-length boundary handling is sensitive.
  - Navigation functions are partial and rely on shell behavior.
- **Study notes**: Good interoperability point between COM moniker world and URLMON protocol stack.

## FILE: `sources/gaming/wine/dlls/urlmon/umstream.c`
- **Purpose**: Implements `URLOpenBlockingStream*` / `URLOpenStream*` wrappers using moniker binding + proxy `IBindStatusCallback`.
- **Important symbols/config**:
  - `ProxyBindStatusCallback` adapter; two vtables: blocking vs async bind flags.
  - `URLStartDownload` sets up URL moniker, bind context, callback registration, bind to `IStream`.
- **Dependencies**: Moniker APIs, bind context/callback registration, ANSI/Wide conversion.
- **Integration role**: Convenience API layer for stream-style URL access.
- **Risks**:
  - Callback proxy has fixed AddRef/Release values (stack-lifetime pattern; fragile if reused unexpectedly).
  - `URLOpenPullStreamW` is stubbed.
- **Study notes**: Minimal wrapper logic; behavior mostly inherits from moniker/protocol subsystem.

## FILE: `sources/gaming/wine/dlls/urlmon/uri.c`
- **Purpose**: URLMON URI-level wrappers for combine/parse, with protocol-specific override path before generic fallback.
- **Important symbols/config**:
  - `find_domain_name` heuristic for deriving effective domain.
  - `CoInternetCombineIUri`, `CoInternetCombineUrlEx`, `CoInternetParseIUri` call `IInternetProtocolInfo` first, else private fallback.
- **Dependencies**: `IInternetProtocolInfo`, private `PrivateCoInternet*` helpers, canonicalized URI extraction (`wine_get_canonicalized_uri`).
- **Integration role**: Behavior bridge ensuring protocol-specific parsing/combine semantics when available.
- **Risks**:
  - Unsupported unknown `IUri` implementations return `E_NOTIMPL`.
  - Domain heuristic is compatibility-tuned and may diverge on unusual TLD/IDN cases.
- **Study notes**: Important when debugging scheme-specific URL parse/combine differences vs generic URI behavior.

## FILE: `sources/gaming/wine/dlls/urlmon/urlmon.inf`
- **Purpose**: INF-based registry defaults for zone maps and zone policy/action values (HKCU + HKLM) used at DLL register/unregister time.
- **Important symbols/config**:
  - `ZoneMap.Reg` defaults (`ProtocolDefaults`, domains/ranges scaffolding, intranet options).
  - `Zones.Reg` populates zones `0..4` with `DisplayName`, `Description`, `CurrentLevel`, `Flags`, and many action codes (`1001`, `1400`, `1A00`, etc.).
  - `[Strings]` mirrors English zone labels/descriptions.
- **Dependencies**: Consumed via `RegInstall` call in `urlmon_main.c`.
- **Integration role**: Seed policy data that `sec_mgr.c` reads for zone and action decisions.
- **Risks**:
  - Large policy table is error-prone; mismatches with resource strings or expected defaults can alter security behavior.
- **Study notes**: Treat as baseline policy definition; cross-check with Windows defaults when validating compatibility.

## FILE: `sources/gaming/wine/dlls/urlmon/urlmon.rc`
- **Purpose**: Resource script for UI dialog, strings, and embedded registration assets (`urlmon.rgs`, `urlmon.inf`).
- **Important symbols/config**:
  - ActiveX install warning dialog template.
  - String table includes install prompts and zone names/descriptions.
  - Resource entries: `WINE_REGISTRY urlmon.rgs`, `REGINST urlmon.inf`.
- **Dependencies**: `resource.h` IDs; used by runtime `LoadStringW` and installer/registration flows.
- **Integration role**: User-visible text and packaged registry metadata.
- **Risks**: Text drift vs `.inf` comments warns explicitly; should remain consistent.
- **Study notes**: Resource consistency impacts both UI and zone-manager language behavior.

## FILE: `sources/gaming/wine/dlls/urlmon/urlmon.rgs`
- **Purpose**: COM/registry script defining protocol handlers/filters and IE-related feature-control/default keys.
- **Important symbols/config**:
  - `HKCR\PROTOCOLS\Handler` entries for `http/https/ftp/file/mk/...` with CLSIDs.
  - `HKCR\PROTOCOLS\Filter` entries for compression filter CLSID.
  - User-agent and IE FeatureControl scaffolding under HKCU/HKLM.
- **Dependencies**: Loaded during registration (`URLMON_DllRegisterServer` path + resources).
- **Integration role**: Connects scheme strings to CLSIDs consumed by `session.c` lookup logic.
- **Risks**: Registration correctness directly affects handler resolution.
- **Study notes**: Registry contract file for protocol discovery.

## FILE: `sources/gaming/wine/dlls/urlmon/urlmon.spec`
- **Purpose**: Export map (names/ordinals/signatures/stubs/forwarders) defining URLMON DLL ABI surface.
- **Important symbols/config**:
  - Hardcoded ordinals for legacy compatibility.
  - Mix of implemented, stubbed, and forwarded APIs (e.g., to `iertutil`, `propsys`).
  - Private exports (`DllCanUnloadNow`, `DllGetClassObject`, etc.).
- **Dependencies**: Must match implemented symbols and external forwarded DLL contracts.
- **Integration role**: ABI compatibility boundary for consumers.
- **Risks**: Signature/ordinal drift would break binary compatibility.
- **Study notes**: Primary reference when auditing coverage gaps (stubs vs implemented code).

## FILE: `sources/gaming/wine/dlls/urlmon/urlmon_main.c`
- **Purpose**: URLMON core DLL lifecycle, class factory wiring, registration, shared utilities, and miscellaneous exported helper stubs.
- **Important symbols/config**:
  - `DllMain`, module refcount (`URLMON_LockModule`), TLS management (`get_tls_data`, `detach_thread`).
  - Class factory table `object_creation[]` linking CLSIDs to constructors/protocol names.
  - `DllGetClassObject`, `DllRegisterServer`/`DllUnregisterServer` with INF registration.
  - Utility APIs: `ReleaseBindInfo`, `CopyStgMedium`, `CopyBindInfo`, plus many stubs.
- **Dependencies**: URLMON proxy helpers (`URLMON_*`), advpack `RegInstall`, WinINet session cleanup, session subsystem.
- **Integration role**: Central glue that instantiates all major URLMON COM classes and manages process lifecycle.
- **Risks**:
  - Some exported APIs intentionally stubbed or partial.
  - Registration helper assumes `advpack`/`RegInstall` availability.
  - Memory/resource management correctness in bind-info copy/release is critical.
- **Study notes**: Start here for architecture map: constructors, registrations, unload semantics.

## FILE: `sources/gaming/wine/dlls/urlmon/urlmon_main.h`
- **Purpose**: Internal header defining shared types, flags, prototypes, and helper inlines across URLMON sources.
- **Important symbols/config**:
  - `Protocol` + `ProtocolVtbl` abstraction and detailed flag semantics comments.
  - `BindProtocol` structure used by binding subsystem.
  - Declarations for constructors, session/security/protocol helpers, TLS and notification-window helpers.
- **Dependencies**: Core Win32/COM headers, WinINet, Wine list utilities.
- **Integration role**: Contract layer between modules; especially important for protocol state machine consistency.
- **Risks**: Flag misuse or struct layout divergence would cause subtle behavior bugs.
- **Study notes**: The flag commentary is essential for understanding native-compatible `Read`/`ReportData` behavior.

## FILE: `sources/gaming/wine/dlls/urlmon/urlmon_urlmon.idl`
- **Purpose**: IDL definitions of URLMON coclasses/interfaces, threading models, and UUID mappings.
- **Important symbols/config**:
  - Coclasses: `StdURLMoniker`, protocol handlers (`HttpProtocol`, `MkProtocol`, etc.), security/zone managers, `DeCompMimeFilter`, `PersistentZoneIdentifier`.
  - `#pragma makedep proxy/register` for generated proxy/registration artifacts.
- **Dependencies**: `urlmon.idl`; build-generated COM proxy/stub and registry metadata.
- **Integration role**: Authoritative COM metadata matching constructors/CLSIDs used in `urlmon_main.c` and `urlmon.rgs`.
- **Risks**: UUID/interface/threading mismatch would break COM activation or marshaling assumptions.
- **Study notes**: Cross-check with `.rgs` and class factory table when debugging activation failures.

