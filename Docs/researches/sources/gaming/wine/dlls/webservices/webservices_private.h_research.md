# Research: sources/gaming/wine/dlls/webservices/webservices_private.h

Source group: `group-019617-e8c34be53464`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/webservices/string.c`

- **Purpose**: Implements `WS_XML_STRING` dictionary intern/dedup logic for WebServices XML/binary paths, plus public helpers `WsGetDictionary` and `WsXmlStringEquals`.
- **Important symbols/config**:
  - `dict_builtin` (mutable runtime dictionary) guarded by `dict_cs`.
  - `dict_builtin_static` (large prebuilt immutable dictionary) with `dict_strings[]` + `dict_sorted[]`.
  - `find_string()` does binary search over `sorted` indexes; returns `-1` when found, insertion index otherwise.
  - `grow_dict()`, `insert_string()`, `add_xml_string()`, `dup_xml_string()` manage intern lifecycle.
  - Quotas: `MIN_DICTIONARY_SIZE=256`, `MAX_DICTIONARY_SIZE=2048`.
- **Dependencies**: Uses Win32 sync (`CRITICAL_SECTION`), Wine debug helpers, and internal `struct dictionary` from `webservices_private.h`.
- **Integration role**: Shared string canonicalization layer used by writer/reader paths to reduce allocations and enable dictionary IDs in binary XML encoding.
- **Risks**:
  - `grow_dict()` reallocation growth uses `max(dict->size * 2, size)` instead of explicit `stringCount + size`; currently mostly safe for `size=1` call sites but fragile for larger future inserts.
  - Global mutable dictionary is process-wide; correctness depends on consistent lock usage.
  - On dictionary insert failure, callers may continue with non-dictionary strings (fallback path), creating mixed behavior.
- **Study notes**: The static dictionary contains protocol-heavy SOAP/WS-* tokens and is central to binary XML interoperability; track ID stability carefully across versions.

---

## `sources/gaming/wine/dlls/webservices/url.c`

- **Purpose**: Implements URL decode/encode APIs: `WsDecodeUrl` (string → `WS_HTTP_URL`) and `WsEncodeUrl` (`WS_URL` → string).
- **Important symbols/config**:
  - Scheme handling: `http`, `https`, `net.tcp`, `soap.udp`, `net.pipe`.
  - `default_port()` assigns implicit ports (80/443/808/65535).
  - Percent decoding and UTF-8 conversion path in `url_decode()`; percent encoding in `url_encode()` with `escape_size()`.
  - Parsing splits into scheme/host/port/path/query/fragment with basic IPv6 bracket support.
- **Dependencies**: Win32 charset conversion APIs (`WideCharToMultiByte`, `MultiByteToWideChar`), heap allocators `ws_alloc/ws_free`.
- **Integration role**: Canonical URL parser/formatter feeding channel/proxy/network setup code in webservices DLL.
- **Risks**:
  - `flags` are largely unimplemented (`E_NOTIMPL`), limiting parity with native behavior.
  - Parser is manual and permissive; edge cases (multiple `#`, malformed host/port variants) may diverge from Windows.
  - Error object is ignored (`FIXME`), reducing diagnostics.
- **Study notes**: Encoding rules are selective via `except` sets; verify behavior per component (host/path/query/fragment) before changing escaping policy.

---

## `sources/gaming/wine/dlls/webservices/webservices.spec`

- **Purpose**: Export table for `webservices.dll` ABI (stdcall signatures, stubs, ordinals-by-name behavior).
- **Important symbols/config**:
  - `@ stdcall ...` entries are implemented exports.
  - `@ stub ...` entries are declared but not implemented.
  - Includes core writer/reader/channel/proxy/message APIs plus URL/string functions.
- **Dependencies**: Must stay synchronized with C implementations and Wine loader/export expectations.
- **Integration role**: Contract surface for consumers linking against `webservices`; determines runtime availability and call signatures.
- **Risks**:
  - Large stubbed surface implies incomplete API compatibility.
  - Signature drift between `.spec` and C prototypes can cause ABI/runtime faults.
- **Study notes**: Use this file as the authoritative “implemented vs missing” matrix when planning compatibility work.

---

## `sources/gaming/wine/dlls/webservices/webservices_private.h`

- **Purpose**: Internal shared header for the webservices module: core structs, helper APIs, constants, and binary XML record definitions.
- **Important symbols/config**:
  - `struct xmlbuf`, `struct dictionary`, `struct node`, property helpers, message/channel helper prototypes.
  - Binary XML `enum record_type` (token IDs used by writer/reader binary encoding).
  - Time/integer bounds (`TICKS_*`, `MAX_INT*`, `MAX_UINT*`) and calendaring helpers (`month_days`, `leap_year`).
  - Nil/parent validation helpers: `is_nil_value()`, `is_valid_parent()`.
- **Dependencies**: Includes WinHTTP and WebServices public types; consumed across writer/reader/message/url/string modules.
- **Integration role**: Internal ABI glue for all compilation units in `dlls/webservices`.
- **Risks**:
  - Changes ripple broadly; small enum/struct shifts can break binary format logic.
  - Many APIs are tightly coupled to node tree and dictionary internals.
- **Study notes**: Treat `record_type` and dictionary semantics as protocol-level contracts, not just local implementation details.

---

## `sources/gaming/wine/dlls/webservices/writer.c`

- **Purpose**: Main XML writer implementation for text and binary encodings, including node-tree construction, serialization, namespace handling, and typed value marshaling.
- **Important symbols/config**:
  - Core object: `struct writer` with lock, state machine (`enum writer_state`), output mode, dictionary config, and properties (`writer_props`).
  - Public lifecycle/config APIs: `WsCreateWriter`, `WsSetOutput`, `WsSetOutputToBuffer`, `WsFlushWriter`, `WsFreeWriter`.
  - Serialization paths: text (`<xml...>`) vs binary record-token emission (`RECORD_*` from private header).
  - Type marshaling stack: `write_type*()` family for primitive/struct/enum/array/union and `WsWriteType`/`WsWriteValue`.
  - Namespace and QName flow: `set_namespaces`, `write_namespace_attribute*`, `find_prefix`, `WsWriteQualifiedName`.
- **Dependencies**:
  - Internal allocators/node helpers (`alloc_node`, `append_attribute`, movement helpers).
  - Dictionary intern functions (`dup_xml_string`, `WsXmlStringEquals`) and optional dynamic dictionary callback.
  - Win32 conversion/math/FP control functions for text formatting.
- **Integration role**: Central producer for outbound XML payloads used by message/channel/proxy layers; also supports copy-from-reader (`WsCopyNode`) and buffer cloning APIs.
- **Risks**:
  - Multiple `FIXME`/`E_NOTIMPL` branches (unsupported charset/features/types/mappings) indicate partial implementation.
  - `format_datetime()` uses fixed `#define TZ_OFFSET 8`, not system timezone-aware; likely incorrect outside that offset.
  - `WsWriteArray()` loop uses `for (i = offset; i < count; i++)` with `(offset + i)` indexing, which appears inconsistent and likely mishandles nonzero offsets.
  - Error object/async parameters are frequently ignored, reducing API behavioral fidelity.
- **Study notes**: Best mental model is “DOM-like node tree + immediate byte emission”; state transitions (`STARTELEMENT`, `STARTATTRIBUTE`, `TEXT`, etc.) are critical to understanding valid call sequences and failure modes.

