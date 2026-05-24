# Research: sources/gaming/wine/dlls/xmllite/xmllite_private.h

Source group: `group-019900-cf391e0843a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/xmllite/Makefile.in`

- **Purpose**: Build definition for Wine’s `xmllite.dll` module and its import library `xmllite`.
- **Important symbols/config**:
  - `MODULE = xmllite.dll`
  - `IMPORTLIB = xmllite`
  - `SOURCES = reader.c writer.c`
- **Dependencies**: Implicitly depends on Wine build system rules for DLLs/import libs.
- **Integration role**: Declares the xmllite unit as a two-source implementation (reader + writer), with exports later declared in `.spec`.
- **Risks**: Very low; changes here can accidentally drop source files from build or break symbol export packaging.
- **Study notes**: This is the module entry point for build composition; all functionality lives in `reader.c` and `writer.c`.

## FILE: `sources/gaming/wine/dlls/xmllite/reader.c`

- **Purpose**: Implements COM `IXmlReader` and `IXmlReaderInput` for streaming XML parsing compatible with Windows XMLLite behavior.
- **Important symbols/config**:
  - Core structs: `xmlreader`, `xmlreaderinput`, `input_buffer`, `encoded_buffer`, `strval`, `attribute`, `element`, `ns`.
  - State machines:
    - Document parse phases: `XmlReaderInternalState` (`Initial`, `Misc_DTD`, `DTD`, `Element`, `Content`, `Eof`, etc.).
    - Incremental resume states: `XmlReaderResumeState` (`PITarget`, `Comment`, `CDATA`, `STag`, `CharData`, etc.).
  - Defaults/properties:
    - `dtdmode = DtdProcessing_Prohibit` by default.
    - `max_depth = 256` (enforced by `reader_inc_depth`, returns `SC_E_MAXELEMENTDEPTH`).
  - Encoding path:
    - Detect UTF-8/UTF-16 via BOM/content (`readerinput_detectencoding`), convert into UTF-16 buffer, normalize CR/LF (`fixup_buffer_cr`).
  - Entry points:
    - `CreateXmlReader`, `CreateXmlReaderInputWithEncodingName`, `CreateXmlReaderInputWithEncodingCodePage`.
- **Dependencies**:
  - COM interfaces: `IUnknown`, `IXmlReader`, `IXmlReaderInput`, `ISequentialStream`, `IStream`, `IMalloc`.
  - Win32 conversion APIs: `MultiByteToWideChar`.
  - Shared private helpers from `xmllite_private.h` (allocation wrappers, XML char/name validators, encoding helpers).
  - Wine infra: `wine/debug.h`, `wine/list.h`.
- **Integration role**:
  - Provides pull-parser behavior (`Read`, attribute navigation, namespace resolution, line/position tracking) used by Wine consumers and by this module’s writer copy APIs.
  - Supplies export-visible creation routines referenced in `.spec`.
- **Risks**:
  - Several `FIXME`/`E_NOTIMPL` paths (e.g., internal DTD subset parsing, undeclared entities, some properties/methods like `GetBaseUri`, `IsDefault`) indicate incomplete compatibility.
  - Complex in-place buffer mutation during entity replacement and incremental parsing is correctness-sensitive.
  - Pending async-like handling (`E_PENDING`) increases state complexity.
  - Namespace handling has known TODO (`need to check for defined namespace to reject invalid prefix`).
- **Study notes**:
  - Read in this order: buffer/encoding pipeline -> token parsers (`name`, `qname`, attrs, refs) -> top-level dispatcher `reader_parse_nextnode` -> COM method wrappers.
  - `strval` is central: often references buffer slices lazily; materializes null-terminated strings only when needed.

## FILE: `sources/gaming/wine/dlls/xmllite/writer.c`

- **Purpose**: Implements COM `IXmlWriter` and `IXmlWriterOutput` for XML emission with namespace handling, escaping, encoding conversion, and stream flushing.
- **Important symbols/config**:
  - Core structs: `xmlwriter`, `xmlwriteroutput`, `output_buffer`, `element`, `ns`.
  - Writer state machine: `XmlWriterState` (`Initial`, `Ready`, `DocStarted`, `ElemStarted`, `Content`, `DocClosed`, etc.).
  - Defaults:
    - `bom = TRUE`
    - `conformance = XmlConformanceLevel_Document`
  - Output/encoding path:
    - Buffer initialized with code page from `get_code_page`.
    - UTF-16 direct copy or `WideCharToMultiByte` conversion for other encodings.
    - BOM currently only emitted explicitly for UTF-16 (`write_encoding_bom`).
  - Namespace stack:
    - Per-element namespace list; delayed `xmlns` emission when closing/opening start tag (`writer_output_ns` / `writer_close_starttag`).
  - Entry points:
    - `CreateXmlWriter`, `CreateXmlWriterOutputWithEncodingName`, `CreateXmlWriterOutputWithEncodingCodePage`.
- **Dependencies**:
  - COM interfaces: `IXmlWriter`, `IXmlWriterOutput`, `ISequentialStream`, `IStream`, `IMalloc`.
  - Reader interop: `WriteNode`/`WriteAttributes` consume `IXmlReader`.
  - Shared helpers from `xmllite_private.h` and parser-side char validation functions.
  - Wine infra: debug + intrusive lists.
- **Integration role**:
  - Complements `reader.c` as the write-side API surface for xmllite DLL.
  - Supports stream-backed output and reader-to-writer forwarding (`WriteNode*`), enabling XML transform/copy flows.
- **Risks**:
  - Multiple `FIXME`/`E_NOTIMPL` areas (notably namespace prefix autogeneration).
  - State transition correctness is critical; many APIs return `WR_E_INVALIDACTION` depending on current state.
  - Escaping is selective by API (`WriteString` escaped, `WriteRaw` not escaped), so caller misuse can generate malformed XML.
  - Namespace matching semantics are subtle; behavior differences from native XMLLite may surface in edge cases.
- **Study notes**:
  - Track lifecycle: `SetOutput` -> optional `WriteStartDocument` -> element/attribute/content writes -> `WriteEndDocument`/`Flush`.
  - Understand two layers: API-level state validation plus low-level buffered encoding/write.

## FILE: `sources/gaming/wine/dlls/xmllite/xmllite.spec`

- **Purpose**: Declares exported stdcall entry points for the xmllite DLL.
- **Important symbols/config**:
  - Exports:
    - `CreateXmlReader`
    - `CreateXmlReaderInputWithEncodingCodePage`
    - `CreateXmlReaderInputWithEncodingName`
    - `CreateXmlWriter`
    - `CreateXmlWriterOutputWithEncodingCodePage`
    - `CreateXmlWriterOutputWithEncodingName`
- **Dependencies**: Must match implemented signatures in `reader.c`/`writer.c`.
- **Integration role**: ABI contract between Wine DLL and callers.
- **Risks**: Signature/order mismatch would break runtime calls; this file is small but high-impact for binary compatibility.
- **Study notes**: Use this as the authoritative exported API list when tracing external usage.

## FILE: `sources/gaming/wine/dlls/xmllite/xmllite_private.h`

- **Purpose**: Shared internal helpers/types for reader/writer implementations.
- **Important symbols/config**:
  - Allocator wrappers: `m_alloc`, `m_realloc`, `m_free` (switching between `IMalloc` and CRT allocators).
  - `xml_encoding` enum: `USASCII`, `UTF16`, `UTF8`, `Unknown`.
  - Shared function declarations: encoding mapping/lookup + XML name/char validators.
  - Inline char classification:
    - `is_char` (XML character validity, including surrogate ranges)
    - `is_wchar_space`
- **Dependencies**: Requires COM `IMalloc`; used by both `reader.c` and `writer.c`.
- **Integration role**: Central consistency point for memory policy and XML lexical validation primitives.
- **Risks**:
  - `is_char` treats surrogate halves as individually valid (pragmatic for WCHAR stream processing but can hide pair-validation issues unless callers check pairs).
  - Any change here affects both parser and writer behavior globally.
- **Study notes**: This header is the minimal shared contract between the two large C files; start here to understand common invariants.

