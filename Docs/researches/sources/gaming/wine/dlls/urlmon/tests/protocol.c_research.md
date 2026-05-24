# Research: sources/gaming/wine/dlls/urlmon/tests/protocol.c

Source group: `group-019536-b654c3a139f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/urlmon/tests/protocol.c`

- **Purpose**: Large conformance test suite for URLMON protocol handlers and binding pipeline behavior (`file/http/https/ftp/mk/its` + custom `test:` namespace), including async notifications, MIME filtering, redirects, COM aggregation, and binding/session integration.
- **Important symbols/configuration**:
  - Expectation harness macros: `DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`, etc. drive strict call-sequence assertions.
  - Global test state: `tested_protocol`, `bindf`, `pi`, `bindinfo_options`, `state`, `prot_state`, `first_data_notif`, `test_redirect`, `mimefilter_test`, `direct_read`, `short_read`, `test_abort`, `no_aggregation`, etc.
  - Stub COM objects used as probes: `IInternetProtocolSink` (`protocol_sink`), `IInternetBindInfo` (`bind_info`), `IServiceProvider`, `IHttpNegotiate2`, `IHttpSecurity`, `IBindCallbackRedirect`, `IStream`, custom protocol implementation `Protocol` (`IInternetProtocolEx` + `IInternetPriority`).
  - Test flags (`TEST_*`) compose scenarios (redirect, StartEx/IUri path, emulate protocol, filter, cache, abort, disable auto-redirect, result-from-lock, CreateBinding path).
  - Dynamic imports: `CoInternetGetSession`, `ReleaseBindInfo`, `CreateUri`.
- **Dependencies**:
  - URLMON/WinINet/OLE COM interfaces (`urlmon.h`, `wininet.h`, `ole2.h`), class IDs for built-in protocol handlers, URL cache APIs, threading/events.
  - External endpoint assumptions for HTTP/HTTPS/FTP tests (`test.winehq.org`, etc.), plus local filesystem for file protocol fixtures.
- **Integration role**:
  - Validates Wine’s URLMON behavior against Windows quirks across IE generations (many `broken(...)`/`todo_wine` guards).
  - Exercises end-to-end interaction points: `IInternetSession::CreateBinding`, namespace registration, protocol class factory aggregation, sink notifications (`ReportProgress/ReportData/ReportResult/Switch`), priority propagation, and MIME filter registration.
- **Risks / fragile areas**:
  - Heavy global mutable state and cross-thread signaling (`event_*`) can cause ordering-sensitive flakiness.
  - Network-dependent tests may be unstable outside expected infra.
  - Version-specific behavior branches are extensive; easy to regress legacy compatibility.
  - Redirect and aggregation paths are subtle (notably refcount/outer delegation checks).
- **Study notes**:
  - Read by flow: `init_test` → `test_*_protocol_url` / `test_binding` → sink callbacks.
  - For async behavior, focus on `call_continue`, `ProtocolSink_ReportData`, `ProtocolEmul_Continue`, and `thread_proc`.
  - For custom protocol emulation, focus on `ClassFactory_CreateInstance`, `ProtocolUnk_*`, `ProtocolEmul_*`.
  - For MIME filter path, follow `register_filter`, `MimeProtocol*`, and `MimeProtocolSink*`.

## `sources/gaming/wine/dlls/urlmon/tests/sec_mgr.c`

- **Purpose**: Conformance tests for URLMON security/zone APIs: URL-to-zone/security-id mapping, security URL canonicalization (`CoInternetGetSecurityUrl`/`Ex`), zone policy queries, zone domain registry mappings, feature-zone elevation checks, and `PersistentZoneIdentifier` COM object behavior.
- **Important symbols/configuration**:
  - Dynamic imports: `CoInternetCreateSecurityManager`, `CoInternetCreateZoneManager`, `CoInternetGetSecurityUrl`, `CoInternetGetSecurityUrlEx`, `CreateUri`, `CoInternetGetSession`, feature APIs.
  - Expectation harness and pluggable protocol parse hooks (`ParseUrl_SECURITY_URL_*`, `ProcessUrlAction`) via custom `IInternetProtocolInfo` + namespace registration (`winetest:`).
  - Data-driven test tables:
    - `secmgr_tests`, `sec_url_ex_tests`, `sec_mgr_ex2_tests`, `zone_domain_mappings`, `zone_mapping_tests`, `zone_id_tests`, `persist_file_tests`.
  - Registry paths/constants: ZoneMap Domains and Internet Settings Zones keys in HKCU/HKLM.
- **Dependencies**:
  - URLMON COM interfaces (`IInternetSecurityManager`, `Ex2`, `IInternetZoneManager`, `IZoneIdentifier`, `IPersistFile`).
  - Windows registry and process APIs (domain mapping setup/cleanup, child-process execution for cache-sensitive tests).
  - OLE/URI support (`CreateUri`, `IUri`) for newer API coverage.
- **Integration role**:
  - Serves as regression net for security-zone semantics and Windows-compatible edge cases, including undocumented/quirky behavior and version drift (`broken`, `todo_wine`, hardened IE checks).
  - Verifies that URLMON integrates correctly with protocol parsing, policy lookup, zone enumerators/attributes, and zone identifier persistence semantics.
- **Risks / fragile areas**:
  - Tests mutate real user/machine registry zones; cleanup is best-effort and can be environment-sensitive.
  - Behavior depends on IE hardening mode, admin rights, and OS/IE version differences.
  - Child-process split is required because URLMON caches ZoneMap data; missing isolation can hide defects.
  - Some expectations intentionally allow multiple outcomes; stricter refactors may break cross-version compatibility.
- **Study notes**:
  - Start with `START_TEST(sec_mgr)` dispatch and conditional skips.
  - For mapping/canonicalization, compare old string APIs (`CoInternetGetSecurityUrl`) vs URI APIs (`...Ex`, `SecurityManagerEx2`).
  - For policy mechanics, follow `test_polices`, `test_url_action`, and injected `security_manager` stub.
  - For persistence semantics, trace `test_PersistentZoneIdentifier` plus `test_IPersistFile_iface` matrix (save/load/remove/dirty-state behavior).

