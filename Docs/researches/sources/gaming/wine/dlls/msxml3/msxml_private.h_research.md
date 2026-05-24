# Research: sources/gaming/wine/dlls/msxml3/msxml_private.h

Source group: `group-019199-5b62878b6f62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msxml3/httprequest.c`
- **Purpose:** Implements COM HTTP clients `IXMLHTTPRequest` and `IServerXMLHTTPRequest` for Wine msxml3, including request setup, URL binding, response capture, and ready-state/event behavior.
- **Important symbols/configuration:** `httprequest`, `serverhttp`, `BindStatusCallback`; state machine via `httprequest_setreadystate()`; safety policy via `IObjectSafety` (`safeopt`, `verify_uri()`); request headers list + cached `reqheader_size`; response parsing (`raw_respheaders`, `add_response_header()`); response text encoding detection (`detect_response_encoding()`).
- **Dependencies:** URLMON/COM binding (`IBindStatusCallback`, `IHttpNegotiate`, `IAuthenticate`, `CreateURLMonikerEx2`, `IMoniker_BindToStorage`), URI APIs (`IUri`, `IUriBuilder`), msxml DOM creation (`dom_document_create`, `IXMLDOMDocument3_loadXML`), host-site integration (`IObjectWithSite`, `IHTMLDocument2` URL).
- **Integration role:** Network ingress path for script/COM XML HTTP usage; bridges WinINet/urlmon transport into msxml DOM/variants; used by class factories exposed elsewhere (`XMLHTTPRequest_create`, `ServerXMLHTTP_create`).
- **Risks/gaps:** Multiple `FIXME`/`E_NOTIMPL` paths (`waitForResponse`, options, some interfaces); limited response encoding support (mostly UTF-8/UTF-16LE); partial header parsing edge cases; state/event timing is callback-driven and can be fragile under async races.
- **Study notes:** Track lifecycle of `bsc` (detach/reassign on stop); compare behavior with native MSXML for auth/header casing/error codes; review safety model (`INTERFACESAFE_FOR_UNTRUSTED_DATA`) for same-origin expectations.

### `sources/gaming/wine/dlls/msxml3/main.c`
- **Purpose:** DLL process init/teardown for msxml3: initializes libxml2/libxslt, file I/O callbacks, encoding handlers, schema subsystem, and typelib cleanup.
- **Important symbols/configuration:** `DllMain`; libxml logging adapters (`wineXmlCallbackLog`, `wineXmlCallbackError`); Windows-drive input callbacks (`wineXmlMatch/Open/Read/Close`); `init_char_encoders()` registers extra handlers (`gbk`, `windows-125x`, `iso8859-1`); `DOMDocument_version()`.
- **Dependencies:** libxml2/libxslt APIs, Win32 file APIs (`CreateFileW`, `ReadFile`), internal schema/type library helpers (`schemasInit/Cleanup`, `release_typelib`).
- **Integration role:** Global runtime bootstrap for the whole msxml3 DLL; enables XML/XSLT parsing and platform-compatible file access.
- **Risks/gaps:** DllMain does substantial work (normal in Wine but still sensitive); custom encoding handler registration may diverge from host libxml defaults; callback path assumes Windows-style drive prefixes.
- **Study notes:** Validate teardown order (`xsltCleanupGlobals`, parser cleanup, schema cleanup) against leak/crash reports; check whether all desired code pages are covered for locale-sensitive tests.

### `sources/gaming/wine/dlls/msxml3/msxml.mc`
- **Purpose:** Message compiler source defining SAX/XML HRESULT message texts and symbolic names.
- **Important symbols/configuration:** `FacilityNames(XML=FACILITY_INTERNET)`, `SeverityNames(Error)`; many `E_SAX_*` message IDs (e.g., `0xe002`, `0xe55f`, `0xe57f`).
- **Dependencies:** Consumed by message compiler output and mapped to error enums in headers (notably `msxml_private.h`).
- **Integration role:** Provides human-readable error strings for parser-related HRESULTs across msxml components.
- **Risks/gaps:** Message set appears partial relative to full enum list; metadata consistency (IDs/names/text) must match hardcoded HRESULT constants.
- **Study notes:** Cross-check each `E_SAX_*` here vs `enum error_codes` for completeness and mismatches.

### `sources/gaming/wine/dlls/msxml3/msxml3.manifest`
- **Purpose:** Side-by-side assembly manifest metadata for `msxml3.dll`.
- **Important symbols/configuration:** Assembly identity `Microsoft-Windows-MSXML30`, version `6.0.6000.16386`, token `31bf3856ad364e35`.
- **Dependencies:** Windows loader/SxS manifest handling.
- **Integration role:** Compatibility identity layer so consumers expecting MSXML 3 assembly metadata can bind.
- **Risks/gaps:** Static version/token values can cause subtle app-compat differences if callers compare exact assembly identity.
- **Study notes:** Confirm this identity matches other Wine MSXML manifests and app compatibility shims.

### `sources/gaming/wine/dlls/msxml3/msxml3.spec`
- **Purpose:** Wine export specification file for msxml3 DLL entry points.
- **Important symbols/configuration:** Private exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`; ordinals `6-12` marked `stub`.
- **Dependencies:** Wine build/export system and COM registration/class factory code.
- **Integration role:** Defines binary export surface seen by loader/clients.
- **Risks/gaps:** Stub ordinals indicate unimplemented legacy exports; can break apps importing by ordinal.
- **Study notes:** Identify which ordinals 6–12 map to on native msxml3 and whether real implementations are needed for target apps.

### `sources/gaming/wine/dlls/msxml3/msxml3_v1.idl`
- **Purpose:** IDL wrapper for typelib/regtypelib generation for v1 msxml3 interface set.
- **Important symbols/configuration:** `#pragma makedep regtypelib`; includes `msxml2.idl`.
- **Dependencies:** MIDL/typelib build pipeline and msxml2 IDL definitions.
- **Integration role:** Build-time interface metadata source, not runtime logic.
- **Risks/gaps:** Thin wrapper means interface coverage entirely depends on included IDL; versioning mistakes propagate broadly.
- **Study notes:** Check generated typelib GUID/version alignment with expected COM registration entries.

### `sources/gaming/wine/dlls/msxml3/msxml_dispex.h`
- **Purpose:** Shared dispatch/typeinfo abstraction and helper declarations for msxml COM objects.
- **Important symbols/configuration:** `MSXML_VERSION`, `tid_t` dispatch/typeinfo IDs, `DispatchEx`, `dispex_static_data_t`; helpers like `return_bstr()`, `dom_document_create()`, URL/bind helpers, `get_base_uri()`.
- **Dependencies:** Wine `dispex` runtime, COM typeinfo system, internal URL/binding utilities.
- **Integration role:** Common contract used across multiple msxml classes for `IDispatchEx`, type info lookup, and object creation.
- **Risks/gaps:** `tid_t` ordering/coupling is fragile; mistakes break automation dispatch compatibility.
- **Study notes:** Map each concrete class’s `*_iface_tids` usage back to this header when debugging Invoke/GetIDsOfNames issues.

### `sources/gaming/wine/dlls/msxml3/msxml_private.h`
- **Purpose:** Central internal header for msxml3 internals: error codes, DOM node model, parser/schema/XSLT helpers, constructors, utility inlines.
- **Important symbols/configuration:** Massive `enum error_codes` (`E_SAX_*`, `E_DOM_MAX_ELEMENT_DEPTH`); core structs (`domnode`, `domdoc_properties`); many factory/utility declarations; encoding helpers (`bstr_from_xmlChar`, `xmlchar_from_wchar`); `array_reserve()`.
- **Dependencies:** libxml2/libxslt types, Wine list/dispex, COM/MSXML interfaces.
- **Integration role:** Shared internal API boundary connecting parser, DOM, schema cache, SAX, XSLT, HTTP, and writer modules.
- **Risks/gaps:** Large shared header increases coupling; invariant violations in `domnode` ownership/flags can cause deep correctness issues.
- **Study notes:** Treat this as the dependency map for the whole DLL; when tracing behavior, start from relevant extern declaration here.

### `sources/gaming/wine/dlls/msxml3/mxnamespace.c`
- **Purpose:** Implements `IMXNamespaceManager` and `IVBMXNamespaceManager` namespace context stack and prefix/URI lookup.
- **Important symbols/configuration:** `namespacemanager`, `nscontext`; default `xml` prefix seeded in each context; override behavior via `allowOverride`; context stack ops (`pushContext`, `popContext`); many VB-facing methods delegate to core interface.
- **Dependencies:** COM automation (`IDispatchEx`), MSXML interfaces, Wine list utilities.
- **Integration role:** Namespace resolution service for SAX/DOM/XPath workflows that require scoped prefix mappings.
- **Risks/gaps:** Several stubs (`reset`, `pushNodeContext`, VB prefix collection getters, URI-from-node); potential bug risk in `getURI` path setting `*uri_len` after failed lookup.
- **Study notes:** Verify context ordering semantics (head as current scope) and index behavior in `getDeclaredPrefix`/`getPrefix`.

### `sources/gaming/wine/dlls/msxml3/mxwriter.c`
- **Purpose:** Implements `IMXWriter` plus SAX/VB SAX handler interfaces for serializing XML/DTD/content to stream or in-memory BSTR.
- **Important symbols/configuration:** `mxwriter` state machine (indent/newline/cdata/open-element); encoding map (`xml_encoding_map`) with code pages; output buffering (`encoded_buffer`, `output_buffer`), property flags (`BOM`, `Indent`, `OmitXmlDecl`, `DisableEscaping`, etc.); `mxattributes` container implementing `IMXAttributes`/`ISAXAttributes`/`IVBSAXAttributes`.
- **Dependencies:** COM + `IDispatchEx`, Win32 charset conversion (`WideCharToMultiByte`), stream I/O (`IStream`), MSXML SAX interface contracts.
- **Integration role:** Primary XML emission component for SAX pipelines and scriptable writer scenarios; bridges parser/events to encoded serialized output.
- **Risks/gaps:** Numerous `E_NOTIMPL` stubs (parts of DTD/entity/error handling and attribute APIs); behavior differs by `class_version` (MSXML3/4/6 checks), so compatibility bugs are version-sensitive; encoding support limited to listed map.
- **Study notes:** For correctness debugging, follow `startDocument -> startElement/characters/endElement -> endDocument` and watch `element` pending-close semantics; test both stream output and BSTR accumulation paths.

