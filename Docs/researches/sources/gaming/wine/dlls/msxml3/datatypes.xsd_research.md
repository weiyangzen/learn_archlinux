# Research: sources/gaming/wine/dlls/msxml3/datatypes.xsd

Source group: `group-019198-101ef28eb12c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msxml3/Makefile.in`
- **Purpose:** Build recipe for `msxml3.dll` in Wine’s MSXML layer.
- **Important symbols/config:** `MODULE`, `IMPORTS`, `EXTRAINCL`, version metadata (`VER_*`), and full `SOURCES` list (DOM nodes, parser, SAX, XSL pattern lexer/parser, resources, IDL).
- **Dependencies:** PE imports include libxslt/libxml2 wrappers plus COM/Win32 libs (`uuid`, `urlmon`, `oleaut32`, etc.).
- **Integration role:** Defines compilation/link boundary for all msxml3 components and typelib/resource generation inputs.
- **Risks:** Build/link fragility if libxml/libxslt flags diverge; wide source surface means regressions can cross-cut parser/COM/script behavior.
- **Study notes:** Use this file as the module map before drilling into implementation files.

## `sources/gaming/wine/dlls/msxml3/attribute.c`
- **Purpose:** COM wrapper for DOM attribute nodes (`IXMLDOMAttribute`).
- **Important symbols:** `domattr` struct (`DispatchEx`, iface, `refcount`, `domnode*`), `domattr_vtbl`, `create_attribute`.
- **Dependencies:** Heavy delegation to shared node helpers (`node_get_*`, `node_put_*`, `node_select_*`, etc.) and `dispex_query_interface`.
- **Integration role:** Provides attribute-specific behavior while reusing generic DOM node core.
- **Risks:** Multiple semi-stubs (`get_definition`, typed value write, transform-to-object); typed-value read has incomplete schema logic (`FIXME`).
- **Study notes:** Namespace prefix/baseName special-case for `xmlns` differs by MSXML version (`domdoc_version != MSXML6`).

## `sources/gaming/wine/dlls/msxml3/bsc.c`
- **Purpose:** URL binding callback implementation (`IBindStatusCallback`) for downloading XML payloads into memory.
- **Important symbols:** `bsc_t` state machine, `create_uri`, `create_moniker_from_url`, `bind_url`, `detach_bsc`.
- **Dependencies:** URLMon/WinINet/Shlwapi/COM stream APIs (`CreateBindCtx`, `RegisterBindStatusCallback`, `CreateUri`, `CoInternetCombineIUri`).
- **Integration role:** Network/file URL fetch bridge used by document loading paths (e.g., `domdoc_load`).
- **Risks:** Minimal error propagation in `OnDataAvailable`; sync-ish flow with in-memory buffering may hurt large payload handling.
- **Study notes:** Non-URL strings are normalized via `PathSearchAndQualifyW` + `UrlApplySchemeW`, then optionally rebased with base URI.

## `sources/gaming/wine/dlls/msxml3/cdata.c`
- **Purpose:** COM implementation of `IXMLDOMCDATASection`/character-data behavior.
- **Important symbols:** `domcdata`, `domcdata_vtbl`, character-data methods (`appendData`, `splitText`, etc.).
- **Dependencies:** Shared node manipulation helpers and `DispatchEx`.
- **Integration role:** Exposes CDATA node semantics through COM while centralizing storage in `domnode`.
- **Risks:** Several methods intentionally return `E_FAIL`/`E_NOTIMPL`; “specified/parsed” are hardcoded true.
- **Study notes:** Child mutation methods reject operations (consistent with character-data leaf constraints), but text mutation APIs are supported.

## `sources/gaming/wine/dlls/msxml3/comment.c`
- **Purpose:** COM wrapper for `IXMLDOMComment`.
- **Important symbols:** `domcomment`, `domcomment_vtbl`, `create_comment`.
- **Dependencies:** Shared node and dispex infrastructure.
- **Integration role:** Implements comment-node access, traversal, and character-data methods.
- **Risks:** Typed-value write and transform-to-object unimplemented; some mutation ops marked “needs tests.”
- **Study notes:** Unlike CDATA, comment insert/replace/append delegate to generic node operations (behavior validity depends on core node checks).

## `sources/gaming/wine/dlls/msxml3/datatypes.xsd`
- **Purpose:** XSD schema defining Microsoft `urn:schemas-microsoft-com:datatypes` aliases and restrictions for XDR compatibility.
- **Important symbols/config:** Many `xsd:simpleType` aliases (`bin.base64`, `date.tz`, `uuid`, etc.), `dt` attribute enumeration, some TODO comments about timezone enforcement.
- **Dependencies:** Standard XSD namespace (`http://www.w3.org/2001/XMLSchema`), consumed by datatype handling code.
- **Integration role:** Canonical datatype vocabulary backing `dt:*` parsing/validation in element typed-value logic.
- **Risks:** Documented TODOs indicate incomplete semantic constraints (timezone-specific enforcement not fully encoded).
- **Study notes:** Good reference when tracing `bstr_to_dt`, `dt_validate`, and element typed conversion behavior.

## `sources/gaming/wine/dlls/msxml3/dispex.c`
- **Purpose:** Shared `IDispatchEx` engine for MSXML COM objects using typelib-driven dispatch.
- **Important symbols:** `DispatchExVtbl`, `get_typeinfo`, `preprocess_dispex_data`, `DispatchEx_InvokeEx`, `dispex_query_interface`.
- **Dependencies:** `ITypeLib/ITypeInfo`, Wine list/locking primitives, `msxml2did.h` DISPIDs.
- **Integration role:** Central late-binding and script automation layer used by nearly every DOM/SAX object wrapper.
- **Risks:** Many optional `IDispatchEx` members are `E_NOTIMPL`; typeinfo lookup relies on registered typelibs; cached global structures require correct teardown (`release_typelib`).
- **Study notes:** `is_propputref_id()` rewrites `PROPERTYPUT` to `PROPERTYPUTREF` for specific DISPIDs, critical for COM property assignment semantics.

## `sources/gaming/wine/dlls/msxml3/docfrag.c`
- **Purpose:** `IXMLDOMDocumentFragment` implementation.
- **Important symbols:** `docfrag`, `docfrag_vtbl`, `create_doc_fragment`.
- **Dependencies:** Generic node/dispex helpers.
- **Integration role:** Supports fragment creation/manipulation from document APIs (`createDocumentFragment` in `domdoc.c`).
- **Risks:** Several TODO/FIXME stubs (definition, typed value write, transform-to-object); namespace/prefix/baseName return null.
- **Study notes:** Fragment allows child edits via delegated node APIs; sibling APIs return null at top-level context.

## `sources/gaming/wine/dlls/msxml3/doctype.c`
- **Purpose:** Partial `IXMLDOMDocumentType` implementation.
- **Important symbols:** `domdoctype`, `domdoctype_vtbl`, `create_doc_type`.
- **Dependencies:** Node/dispex core; includes locale headers but behavior is mostly stubbed.
- **Integration role:** Exposes DOCTYPE nodes to DOM consumers (retrieved via `domdoc_get_doctype`).
- **Risks:** Large unimplemented surface (`E_NOTIMPL` for child access, entities/notations, many DOM ops), so interoperability is incomplete.
- **Study notes:** Implemented pieces are mostly identity/traversal (`name`, siblings, owner document, xml serialization).

## `sources/gaming/wine/dlls/msxml3/domdoc.c`
- **Purpose:** Core `IXMLDOMDocument3` implementation plus persistence, site/safety, connection points, loading/saving, validation, and document properties.
- **Important symbols:** `domdoc` struct, `XMLDOMDocument3Vtbl`, `domdoc_load/domdoc_loadXML/domdoc_save`, `domdoc_setProperty/getProperty`, `create_domdoc`, `dom_document_create`.
- **Dependencies:** libxml2 parser/xpath internals, URLMon binding (`bsc.c`), schema cache interfaces, COM persistence/event interfaces.
- **Integration role:** Central orchestrator for document lifecycle, parsing, DOM tree attachment, schema/property state, and automation/event exposure.
- **Risks:** Mixed completeness (many stubs: abort, importNode, event sinks, some validation/event features); async flag exists but load path behaves synchronously; property handling version-dependent and partially ignored.
- **Study notes:** `attach_doc_node()` replaces children while preserving document object identity; `setProperty` includes security-relevant knobs (`ProhibitDTD`, `MaxElementDepth`, `NormalizeAttributeValues`).

## `sources/gaming/wine/dlls/msxml3/domimpl.c`
- **Purpose:** `IXMLDOMImplementation` object (DOM feature capability checks).
- **Important symbols:** `domimpl`, `domimpl_hasFeature`, `create_dom_implementation`.
- **Dependencies:** `DispatchEx` only; no domnode backing required.
- **Integration role:** Returned by document `get_implementation`, used for `hasFeature` checks.
- **Risks:** Minimal feature matrix; only XML/DOM/MS-DOM with version empty or `1.0`.
- **Study notes:** Lightweight object, straightforward reference counting and automation forwarding.

## `sources/gaming/wine/dlls/msxml3/element.c`
- **Purpose:** `IXMLDOMElement` implementation, including attribute map APIs and typed-value conversion (`dt:*`).
- **Important symbols:** `domelem`, `domelem_vtbl`, `variant_from_dt`, `domelem_put_nodeTypedValue`, `domelem_put_dataType`, `domelem_attr_map`.
- **Dependencies:** Shared node helpers, datatype helpers (`XDR_DT`, `dt_validate`, `bstr_to_dt`), SAFEARRAY/VARIANT conversion utilities.
- **Integration role:** Main element behavior layer for tree ops, attributes, tag search, and schema/datatype-aware value handling.
- **Risks:** Typed conversion coverage uneven (many dt types fallback or `E_NOTIMPL`); base64/binhex conversion complexity is error-prone; normalize is unimplemented.
- **Study notes:** Attribute map functions back `IXMLDOMNamedNodeMap`; typed-value behavior strongly tied to `dt:dt` attribute and preserved text extraction.

## `sources/gaming/wine/dlls/msxml3/entityref.c`
- **Purpose:** `IXMLDOMEntityReference` wrapper.
- **Important symbols:** `entityref`, `entityref_vtbl`, `create_entity_ref`.
- **Dependencies:** Generic node/dispex routines.
- **Integration role:** Represents entity reference nodes created via document APIs.
- **Risks:** Typed value/dataType/definition largely unimplemented; several mutators marked needing tests.
- **Study notes:** Most traversal/mutation delegates to shared node core; namespace URI/prefix are null-returning.

## `sources/gaming/wine/dlls/msxml3/factory.c`
- **Purpose:** COM class factory routing for msxml3 DLL (`DllGetClassObject`) across many CLSIDs and MSXML versions.
- **Important symbols:** `clsid_versions_table`, `get_msxml_version`, `ClassFactory`/`DOMFactory`, `DOMClassFactory_Create`, static factories for XMLHTTP/XMLParser/etc.
- **Dependencies:** COM class factory contracts, many object constructors (`dom_document_create`, `SchemaCache_create`, `SAXXMLReader_create`, etc.), libxml parser headers.
- **Integration role:** Entry-point dispatch that maps requested CLSID to concrete object creator and versioned behavior.
- **Risks:** Unsupported CLSIDs return `CLASS_E_CLASSNOTAVAILABLE`; behavior depends on accurate CLSID-version mapping table.
- **Study notes:** Two factory styles exist: fixed singleton-like (`ClassFactory`) vs heap-allocated version-aware (`DOMFactory`) used for versioned DOM/SAX/schema writers.

