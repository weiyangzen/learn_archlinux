# Research: sources/gaming/wine/include/winhttp.h

Source group: `group-019965-60fddcfc78a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/winevt.h`

**Purpose**
- Declares Wine’s public compatibility surface for Windows Event Log API (`wevtapi.dll`) primitives used by consumers that compile against Wine headers.

**Important symbols / configuration**
- Core handle abstraction: `EVT_HANDLE` (`HANDLE` alias) and `PEVT_HANDLE`.
- Channel config enum: `EVT_CHANNEL_CONFIG_PROPERTY_ID` with channel/logging/publishing property IDs and `...END` sentinel.
- Variant system: `EVT_VARIANT_TYPE`, `EVT_VARIANT_TYPE_MASK`, `EVT_VARIANT_TYPE_ARRAY`, and `EVT_VARIANT` union+`Count`+`Type`.
- Subscription callback contract: `EVT_SUBSCRIBE_CALLBACK` + `EVT_SUBSCRIBE_NOTIFY_ACTION` (`Error` / `Deliver`).
- Exported API declarations include bookmark/render/context/channel config/subscribe/render lifecycle calls: `EvtCreateBookmark`, `EvtCreateRenderContext`, `EvtSubscribe`, `EvtRender`, `EvtClose`, etc.

**Dependencies**
- Direct include: `<wtypes.h>` for Win32 base types (`HANDLE`, `DWORD`, `GUID`, `SYSTEMTIME`, `PSID`, etc.).
- ABI assumptions follow Windows calling convention (`WINAPI`).

**Integration role**
- Header-only contract between app code and Wine’s wevtapi implementation; runtime behavior is in Wine DLLs, this file ensures compile-time type/constant compatibility.

**Risks**
- `EVT_VARIANT.Type` + union member mismatch can cause invalid reads/writes.
- Array semantics depend on `EVT_VARIANT_TYPE_ARRAY` bit and `Count`; easy to misuse.
- Many APIs are buffer-size/output-size based (`...BufferSize`, `...BufferUsed`), requiring careful two-pass allocation.
- Handle lifecycle (`EvtClose`) is caller-managed; leaks are easy.

**Study notes**
- Treat this as an ABI map: verify each enum value against Windows when debugging interop.
- Focus first on `EVT_VARIANT` packing/type-tag usage and subscription flow (`EvtSubscribe` callback contract), since those are highest-friction paths.

---

## `sources/gaming/wine/include/wingdi.h`

**Purpose**
- Massive Win32 GDI/WGL declaration header for Wine, covering 2D drawing, fonts/text, bitmaps, palettes, metafiles, printer/display config, and OpenGL interop entrypoints.

**Important symbols / configuration**
- Export macros and linkage: `WINGDIAPI`, `WGLAPI`, `extern "C"`, A/W dual-type macros (`DECL_WINELIB_TYPE_AW`, `WINELIB_NAME_AW`).
- Core graphics data structures: `BITMAP*`, `BITMAPINFO*`, `LOGBRUSH`, `LOGPEN`, `XFORM`, `TEXTMETRIC*`, `LOGFONT*`, `DEVMODE*`.
- Rendering ops/constants: ROP2/ROP3 (`SRCCOPY`, etc.), stretch modes, map modes, region combine modes, polygon fill/background/graphics modes.
- Font/text stack: charset constants, `ENUMLOGFONT*`, `OUTLINETEXTMETRIC*`, glyph APIs (`GLYPHMETRICS`, `MAT2`, `GetGlyphOutline` flags).
- Metafile stack: classic `META_*` and enhanced metafile `EMR*` record structs/constants (`EMR_MIN..EMR_MAX`, `ENHMETAHEADER`).
- Display configuration block: `DISPLAYCONFIG_*` enums/structs for modern monitor path, scaling, rotation, advanced color, DPI scale.
- WGL bridge: `PIXELFORMATDESCRIPTOR`, layer plane descriptors, `wgl*` context/swap/font functions.
- Huge API prototype surface from object creation/deletion through drawing, text, color management, printing, metafile, and transform operations.

**Dependencies**
- Relies on broad Win32 type ecosystem (`HDC`, `RECT`, `POINTL`, `LUID`, `HANDLE`, etc.) from upstream Windows/Wine base headers.
- Conditional pieces gated by prior includes/macros (`STRICT`, `_WS2DEF_`, `__WINESRC__`, `NOGDI`).

**Integration role**
- Primary ABI contract for any Wine-compiled code touching Win32 graphics/printer/display APIs.
- Central “type and constant truth source” that other Wine modules and external projects include for binary-compatible declarations.

**Risks**
- Very high ABI sensitivity: packing, field order, and constant values must match Windows exactly.
- ANSI/Unicode dual APIs can cause accidental type mismatch if `A/W` routing is inconsistent.
- Duplicate/legacy aliases and typo-compatible constants (e.g., both `GETTECHNOLGY` and `GETTECHNOLOGY`) preserve compatibility but increase confusion.
- Many structs have variable-length tails (`[1]` patterns) requiring manual size math and careful allocation.
- Feature breadth means partial implementation in runtime can compile fine but fail at runtime semantics.

**Study notes**
- Study by subsystem, not linearly: (1) device contexts/objects, (2) bitmap/DIB formats, (3) text/font pipeline, (4) metafile records, (5) display config, (6) WGL.
- For debugging, map failing API to its struct/flag cluster here first, then validate runtime implementation against that contract.

---

## `sources/gaming/wine/include/winhttp.h`

**Purpose**
- Declares Wine’s WinHTTP client API surface: session/connect/request handles, proxy/autoproxy, TLS/security options, async callbacks, and WebSocket extensions.

**Important symbols / configuration**
- Opaque handle type: `HINTERNET`.
- Access/open/request flags: `WINHTTP_FLAG_ASYNC`, `WINHTTP_FLAG_SECURE`, access types (`DEFAULT_PROXY`, `AUTOMATIC_PROXY`, etc.).
- Extensive option ID space for `WinHttpSetOption`/`WinHttpQueryOption` including protocol/timing/stats/proxy/TLS/websocket knobs.
- Errors and status codes: `ERROR_WINHTTP_*`, HTTP status constants, callback status bitmasks.
- Security/TLS configuration flags: protocol enable bits (`TLS1_2`, `TLS1_3`, etc.), cert-ignore flags, auth scheme constants.
- Data model structs: `URL_COMPONENTS`, `WINHTTP_PROXY_INFO`, `WINHTTP_AUTOPROXY_OPTIONS`, proxy result/settings structs, request times/stats, WebSocket enums/status structs.
- API set spans request lifecycle (`WinHttpOpen` → `Connect` → `OpenRequest` → `SendRequest` → `ReceiveResponse` → `ReadData`) plus async callback and WebSocket APIs.

**Dependencies**
- Uses core Win32 types and optionally depends on other headers for conditional structs:
- `_WS2DEF_` enables `WINHTTP_CONNECTION_INFO` with `SOCKADDR_STORAGE`.
- `__SCHANNEL_H__` enables `WINHTTP_SECURITY_INFO` with Schannel context structs.

**Integration role**
- Compile-time compatibility layer for networking clients targeting WinHTTP semantics under Wine.
- Bridges higher-level consumers (launchers/updaters/game services) to Wine’s HTTP/TLS/proxy runtime implementation.

**Risks**
- Option IDs are numerous and version-sensitive; unsupported options can fail at runtime despite successful compile.
- Async mode requires strict callback-state handling; race/lifetime bugs are common.
- Proxy/autoproxy structs include ownership-sensitive pointers and result-free APIs (`WinHttpFreeProxyResult*`, `WinHttpFreeProxySettings`).
- Security flags that relax validation (`IGNORE_*`) are dangerous if used broadly.
- Header duplicates some `NO_*` macros; harmless but can obscure source-of-truth when auditing.

**Study notes**
- Anchor understanding around lifecycle and handle types (`SESSION`, `CONNECT`, `REQUEST`, `WEBSOCKET`).
- Build a quick map of option IDs actually used by your codebase; most debugging effort is usually in options/callback/error triage, not basic send/read calls.

