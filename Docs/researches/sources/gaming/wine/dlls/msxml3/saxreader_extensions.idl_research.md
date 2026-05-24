# Research: sources/gaming/wine/dlls/msxml3/saxreader_extensions.idl

Source group: `group-019201-e71a134bb299`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msxml3/saxreader.c`

- Purpose: Core Wine `msxml3` SAX parser/reader implementation for both `ISAXXMLReader` and `IVBSAXXMLReader`, including parsing engine, handler dispatch, DTD/entity handling, namespace processing, encoding detection/conversion, and helper exported parsers.
- Important symbols/config:
  - Reader state/core objects: `struct saxreader`, `struct saxlocator`, `enum saxreader_state`.
  - Feature bits: `enum saxreader_feature`, `saxreader_feature_map`, `get_saxreader_feature()`, `set_feature_value()/get_feature_value()`.
  - Input/encoding pipeline: `struct input_buffer`, `struct encoded_buffer`, `saxreader_detect_encoding()`, `saxreader_convert_input()`, converters (`convert_utf16be`, `convert_ucs4*`, `MultiByteToWideChar` path).
  - SAX callbacks: `saxlocator_*` functions (`start/endDocument`, `start/endElement`, `characters`, `comment`, `PI`, DTD/decl/lexical callbacks).
  - DTD model: `struct dtd`, `struct element_decl`, `struct attlist_decl`, `struct entity_decl`; parse functions for `DOCTYPE`, `ELEMENT`, `ATTLIST`, `ENTITY`, `NOTATION`.
  - COM plumbing: full vtables for `IVBSAXXMLReader`, `ISAXXMLReader`, `ISAXXMLReaderExtension`, `ISAXLocator`, `IVBSAXLocator`, `ISAXAttributes`, `IVBSAXAttributes`.
  - Limits/properties: `"max-xml-size"`, `"max-element-depth"`, `ProhibitDTD`, `Normalize*`.
- Dependencies:
  - Win32/COM/OLE (`IUnknown`, `IDispatch`, `BSTR`, `VARIANT`, `SafeArray`, `ISequentialStream`).
  - URL binding/moniker helpers (`create_moniker_from_url`, `bind_url`, `detach_bsc` via internal msxml helpers).
  - Internal parser/util helpers from `msxml_private.h` and Wine list/dispex infrastructure.
- Integration role:
  - Serves as SAX front-end for multiple MSXML versions (`MSXML3/4/6` behavior branches).
  - Connects external input forms (`BSTR`, `byte[]`, stream, URL, DOM document) to a unified stream parser.
  - Exposes extension path via `ISAXXMLReaderExtension::parseUTF16` and Wine-specific extension handler property.
- Risks / notable gaps:
  - Several methods are stubbed/partial (`getType*` for attributes, base URL APIs, some feature/property behaviors, external subset in DTD with `FIXME`).
  - Potential property bug: `xmldecl-standalone` getter appears to return `xmldecl_encoding`.
  - Memory-lifetime complexity is high (many `BSTR`/list/stack allocations, entity injection into input buffer, recursive content models).
  - Parser correctness risk around mixed legacy/version-dependent behaviors and partial feature emulation.
- Study notes:
  - Trace execution from `saxreader_parse_stream()` state machine first; then drill into start/end tag + chardata/reference parsing.
  - Keep a map of version gates (`MSXML4`, `MSXML6`) while reading callback positioning and feature semantics.
  - DTD/entity code is substantial and independent; study it as a separate subsystem.

## `sources/gaming/wine/dlls/msxml3/saxreader_extensions.idl`

- Purpose: Defines local COM extension interfaces used by Wine’s SAX reader beyond standard MSXML interfaces.
- Important symbols/config:
  - `ISAXExtensionHandler` (`xmldecl`, `dtd`) for internal extension callbacks, including direct `struct dtd *` handoff.
  - `ISAXXMLReaderExtension` with `parseUTF16(ISequentialStream*)`.
  - `object, local` interfaces with fixed UUIDs.
- Dependencies:
  - IDL imports: `unknwn.idl`, `objidl.idl`, `oaidl.idl`.
  - Relies on `struct dtd` definition from C side (`saxreader.c`).
- Integration role:
  - Binds directly to `saxreader.c` extension property `"http://winehq.org/sax/properties/extension-handler"` and extension interface vtable.
  - Enables Wine-internal consumers to receive structured DTD/xmldecl info not in standard SAX surface.
- Risks:
  - `local` + raw pointer (`struct dtd *`) makes ABI/process-bound usage fragile outside expected in-proc contexts.
- Study notes:
  - Treat this as private extension contract; verify all callers are in-proc and lifetime-safe for `struct dtd *`.

## `sources/gaming/wine/dlls/msxml3/schema.c`

- Purpose: Implements `IXMLDOMSchemaCollection2` schema cache, XDR/XSD ingestion, datatype validation, and schema-based node/document validation using libxml2.
- Important symbols/config:
  - Core types: `schema_cache`, `cache_entry`, `CacheEntryType`.
  - Cache infra: `xmlHashTablePtr cache`, `uris[]` side list, `cache_add_entry/remove_entry`.
  - Schema parse/validate wrappers: `Schema_parse()`, `Schema_validate_tree()`.
  - XDR datatype mapping: `XDR_DT` hash tables (`dt_hash`, `dt_hash_bstr`, `DT_lookup_table`, `str_to_dt`, `bstr_to_dt`).
  - Built-in datatype schema lifecycle: `schemasInit()/schemasCleanup()`, global `datatypes_schema/src`.
  - Version behavior: comments and gates for `MSXML3/4/5/6` support and API differences (`get/remove` not implemented for v6 paths).
- Dependencies:
  - Heavy libxml2 use (`xmlschemas`, parser, xpath, hash, save APIs).
  - Wine COM/dispex/msxml internals (`dom_document_create`, `create_moniker_from_url`, `bind_url`, `stream_wrapper_create`).
  - Resource-backed schema from `DATATYPES` XML resource.
- Integration role:
  - Shared schema service for DOM components needing schema add/get/remove/validate and datatype checks.
  - Hooks libxml external entity loader so `urn:schemas-microsoft-com:datatypes` resolves to built-in resource.
- Risks / notable gaps:
  - Multiple explicit stubs (`validate`, `getSchema`, `getDeclaration`, partial validateOnLoad semantics).
  - Global libxml external entity loader override is process-wide; ordering/thread interactions can be sensitive.
  - Cache lifetime/refcount correctness depends on paired hash + `uris[]` bookkeeping.
  - XDR path depends on XDR→XSD conversion helper (`XDR_to_XSD_doc`) quality.
- Study notes:
  - Follow add-flow by variant type (`VT_BSTR`, `VT_DISPATCH/VT_UNKNOWN`) to understand real-world inputs.
  - Review loader override lifecycle (`schemasInit`/`schemasCleanup`) for global side effects.
  - Validate how `CacheEntryType_NS` is used by `namespaces()` helper path.

## `sources/gaming/wine/dlls/msxml3/schemas.rc`

- Purpose: Resource declaration for built-in XML schema asset(s).
- Important symbols/config:
  - `DATATYPES XML datatypes.xsd` with `@makedep` comment.
- Dependencies:
  - Consumed by `schemasInit()` in `schema.c` via `FindResourceA("DATATYPES","XML")`.
- Integration role:
  - Supplies in-binary XSD content for Microsoft datatypes namespace resolution/validation.
- Risks:
  - If resource name/type changes or file is missing, datatype validation downgrades/fails at runtime.
- Study notes:
  - Keep resource identifier synchronized with `schema.c` lookup constants and packaging/build rules.

