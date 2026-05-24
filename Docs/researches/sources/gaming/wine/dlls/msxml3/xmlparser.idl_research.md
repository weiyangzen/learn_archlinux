# Research: sources/gaming/wine/dlls/msxml3/xmlparser.idl

Source group: `group-019202-6ef26d21327c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msxml3/selection.c`

- **Purpose:** Implements XPath/XSLPattern query result objects (`IXMLDOMSelection` + `IXMLDOMNodeList` behavior) as a static snapshot list, distinct from live child-node lists.
- **Important symbols/config:** `domselection`, `selected_list`, `enumvariant`, `create_selection()`, `create_selection_from_nodeset()`, `select_nodes()`, `xmlRegisterNamespaces()`, `selection_enumvariant`.
- **Dependencies:** COM/Automation (`IXMLDOMSelection`, `IEnumVARIANT`, `DispatchEx`), internal DOM wrappers (`domnode_*`, `create_node`), XPath helpers (`xpath_create_context`, `xpath_eval`), libxml2 (`xmlXPath*`, namespace registration).
- **Integration role:** Bridge between query evaluation and script-visible collection semantics (indexing, iteration, `_newEnum`, numeric dispatch IDs for collection access).
- **Risks/gaps:** Many `IXMLDOMSelection` methods are `E_NOTIMPL` (`expr`, `context`, mutation, clone, properties). `enumvariant_Next()` has a non-obvious extra advance path (“advance one step more”). `create_selection_from_nodeset()` decrements `count` on skipped nodes without compacting indices, risking sparse/null slots.
- **Study notes:** Compare behavior to native MSXML for iteration edge cases, skipped namespace nodes, and numeric dispatch access (`DISPID_DOM_COLLECTION_BASE + idx`).

## `sources/gaming/wine/dlls/msxml3/stylesheet.c`

- **Purpose:** Implements `IXSLTemplate`/`IXSLProcessor` for XSLT-style transformation pipeline.
- **Important symbols/config:** `xsltemplate`, `xslprocessor`, `enum output_type`, `xslprocessor_addParameter()`, `xslprocessor_put_output()`, `xslprocessor_transform()`, `node_transform_node_params()`.
- **Dependencies:** COM DOM interfaces, `DispatchEx`, ASP `IResponse` (`asptlb.h`), stream interfaces (`IStream`, `ISequentialStream`, `IPersistStream*`), internal DOM loader (`dom_document_create`).
- **Integration role:** Provides template ownership + per-run processor state (input, output target, parameters), and adapts transform result to multiple output sinks (string, stream, persist stream, ASP response binary).
- **Risks/gaps:** Large surface still stubbed (`get_input`, owner template, start mode APIs, reset/readystate, addObject, get_stylesheet). Parameter values only support `VT_BSTR`. Namespace URI in parameters is logged unsupported. Limited output VARIANT type handling.
- **Study notes:** Focus on output adapter behavior (seek/load/write paths), error propagation via `VARIANT_BOOL *ret`, and how null/invalid `input`/stylesheet are handled by downstream transform helper.

## `sources/gaming/wine/dlls/msxml3/text.c`

- **Purpose:** COM wrapper for DOM text nodes implementing `IXMLDOMText` and `IXMLDOMCharacterData` semantics.
- **Important symbols/config:** `domtext`, `create_text()`, full `IXMLDOMTextVtbl`, delegation to generic node helpers (`node_get_*`, `node_put_*`, `node_*_data`).
- **Dependencies:** Internal node abstraction (`domnode` + helper API), `DispatchEx`, COM XML DOM interfaces.
- **Integration role:** Text-node-specific behavior layer on top of shared node engine, including traversal, character-data mutation, select/transform helpers, and typed-value delegation.
- **Risks/gaps:** Several methods are stubs (`get_definition`, `transformNodeToObject`). `get_specified`/`get_parsed` hardcode `VARIANT_TRUE`. Typed value/data type operations proxy to parent node and return `S_FALSE` with `VT_NULL` if detached.
- **Study notes:** Verify compatibility of parent-proxied typed-value behavior with native MSXML; this file is mostly a thin adapter, so correctness depends on shared node helpers.

## `sources/gaming/wine/dlls/msxml3/uuid.c`

- **Purpose:** Defines MSXML GUIDs manually to avoid collisions/redefinitions with version-2 UUIDs from `libuuid`.
- **Important symbols/config:** Includes `msxml.h` first, then `initguid.h` + `msxml2.h`; explicit `DEFINE_GUID(CLSID_XMLSchemaCache60, ...)`.
- **Dependencies:** OLE GUID infrastructure and MSXML headers/macros.
- **Integration role:** Build/link-time UUID source for COM class/interface identity consistency.
- **Risks/gaps:** Minimal logic; main risk is GUID mismatch/duplication if header macro behavior changes.
- **Study notes:** Keep in sync with IDL/header evolution; comments explain subtle version-independent CLSID naming differences.

## `sources/gaming/wine/dlls/msxml3/xdr.c`

- **Purpose:** Converts XDR schema documents (`urn:schemas-microsoft-com:xml-data`) into XSD (`http://www.w3.org/2001/XMLSchema`) by transforming libxml tree nodes.
- **Important symbols/config:** `XDR_to_XSD_doc()`, `XDR_E_Schema`, `XDR_E_ElementType`, `XDR_E_AttributeType`, `CONTENT_TYPE`, `ORDER_TYPE`, namespace constants (`DT_href`, `XDR_href`, `XSD_href`), many attribute/element mapping helpers.
- **Dependencies:** libxml2 tree API (`xmlNodePtr`, `xmlAttrPtr`, namespace/property APIs), Wine debug logging.
- **Integration role:** Compatibility bridge for legacy XDR schemas so downstream components can operate on equivalent XSD structure.
- **Risks/gaps:** Heavy reliance on assumptions/asserts (`get_schema`, namespace presence). Unexpected constructs are often only `FIXME`-logged. Some mappings are partial/heuristic (e.g., open content handling, enumeration token splitting, ignored attrs).
- **Study notes:** Validate against real-world XDR corpus; pay attention to namespace propagation, occurrence constraints, and edge cases around `model/content/order` interplay.

## `sources/gaming/wine/dlls/msxml3/xmldoc.c`

- **Purpose:** Implements legacy `IXMLDocument2`/`IXMLElement2` model (older XML DOM API), including in-memory node tree and SAX-based parse/load.
- **Important symbols/config:** Internal `struct node`/`struct attribute`; node lifecycle helpers (`_node_*`), `parse_context` with `ISAXContentHandler` + `ISAXLexicalHandler`, `xmlelem`, `xmlelem_collection`, `xmldoc`, `IPersistStreamInit` implementation.
- **Dependencies:** SAX reader creation (`SAXXMLReader_create`), OLE/COM typeinfo helpers, internal utility functions (`return_bstr`, `array_reserve`, list macros), MSXML constants (`XMLELEMTYPE_*`).
- **Integration role:** Provides COM-compatible older XML document object (`xmlfile`/`XMLDocument` style) separate from newer `IXMLDOMDocument*` stack.
- **Risks/gaps:** Significant unimplemented API surface (many `E_NOTIMPL` stubs across document, collection, persistence). Potential behavior mismatches: uppercasing tag names, whitespace suppression in text-node creation, nonstandard trivial AddRef/Release in stack-based SAX handlers.
- **Study notes:** Core parsing flow is `xmldoc_parse()` -> SAX callbacks -> internal tree. Good target for compatibility testing around processing instructions, DTD name capture, collection enumeration, and mutation semantics.

## `sources/gaming/wine/dlls/msxml3/xmlparser.c`

- **Purpose:** Skeleton implementation of legacy `IXMLParser`/`IXMLNodeSource` COM parser class.
- **Important symbols/config:** `xmlparser` state (`flags`, `state`, `input`, `nodefactory`), implemented methods: `SetFactory`, `GetFactory`, `SetInput`, `GetFlags`, `SetFlags`, `GetParserState`; constructor `XMLParser_create()`.
- **Dependencies:** `xmlparser.idl`-generated interfaces/UUIDs, OLE COM base.
- **Integration role:** Exposes parser coclass/interfaces for compatibility; currently mostly a placeholder with basic object-state plumbing.
- **Risks/gaps:** Most functional parser methods are `E_NOTIMPL` (`Load`, `Run`, URL/entity APIs, errors, suspend/reset). Consumers expecting real parser behavior will fail.
- **Study notes:** Treat as interface-compat shim; feature work would need real parse engine + nodefactory event emission consistent with `IXMLNodeFactory`.

## `sources/gaming/wine/dlls/msxml3/xmlparser.idl`

- **Purpose:** IDL contract for XML parser family (interfaces, enums, error codes, node info struct, coclasses).
- **Important symbols/config:** `IXMLNodeFactory`, `IXMLNodeSource`, `IXMLParser`; enums `XML_NODE_TYPE`, `XML_NODE_SUBTYPE`, `XML_ERROR_CODE`, `XML_PARSER_STATE`, `XML_PARSER_FLAGS`, `XML_NODEFACTORY_EVENT`; `XML_NODE_INFO`; coclasses `XMLParser`, `XMLParser26`, `XMLParser30`, `XMLView`.
- **Dependencies:** COM base IDLs (`unknwn.idl`, `objidl.idl`, `oaidl.idl`), moniker/binding types.
- **Integration role:** ABI/typelib source driving interface layout, DISPIDs/vtables, CLSIDs/ProgIDs; shared contract for runtime and clients.
- **Risks/gaps:** Runtime (`xmlparser.c`) only partially implements this contract, so typelib advertises much more capability than delivered.
- **Study notes:** Use this as authoritative expected behavior surface when auditing implementation coverage and compatibility gaps.

## `sources/gaming/wine/dlls/msxml3/xmlview.c`

- **Purpose:** Implements `XMLView` Active Document behavior by wrapping MSHTML and intercepting moniker/binding flow to transform XML via referenced XSL stylesheet PI.
- **Important symbols/config:** `XMLView` (interfaces: `IPersistMoniker`, `IPersistHistory`, `IOleCommandTarget`, `IOleObject`), helper wrappers `Moniker`, `BindStatusCallback`, `Binding`, flow functions `XMLView_PersistMoniker_Load()`, `handle_xml_load()`, `report_data()`.
- **Dependencies:** COM/OLE binding stack (`IMoniker`, `IBindCtx`, `IBindStatusCallback`, `IBinding`), MSHTML (`CLSID_HTMLDocument`), MSXML DOM (`IXMLDOMDocument3`), stream APIs.
- **Integration role:** Acts as XML document viewer host object (`xmlfile`/`XMLView`) that loads XML, optionally applies stylesheet from `<?xml-stylesheet ...?>`, and feeds transformed output into MSHTML pipeline.
- **Risks/gaps:** Very stub-heavy outside main load path (many `E_NOTIMPL`). PI `href` parsing is ad-hoc and fragile. `OnProgress` handles only select status codes. Error-page handling is placeholder. Potential sync-only behavior where async expected.
- **Study notes:** Key execution path is binder callback aggregation + stream buffering + transform injection; prioritize tests around stylesheet resolution, bind callback semantics, and fallback when XML/XSL parse fails.

