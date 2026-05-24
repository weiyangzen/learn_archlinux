# Research: sources/gaming/wine/dlls/msxml3/parseerror.c

Source group: `group-019200-e57b6b2c55ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msxml3/node.c`
- Purpose: Core DOM engine for Wine `msxml3`; implements node storage/lifecycle, tree mutation, text/value semantics, serialization, parsing, XPath/XSLT integration, validation, and many cross-node helpers used by wrapper COM classes.
- Important symbols/configuration: `struct domnode`, `domnode_create/destroy_tree/addref/release`, `node_insert_before/replace/remove/append`, `node_get_text/node_put_data/node_get_xml/node_save`, `node_transform_node_params`, `parse_stream` + SAX handler vtables, `create_xmldoc_from_domdoc`, `domdoc_properties` (`preserving`, `validating`, `prohibit_dtd`, `XPath`, `max_element_depth`), custom `IID_domnode`, `DOMNODE_*` flags (read-only/ns decl/ignored whitespace/parsed value).
- Dependencies: Heavy COM/OLE (`IXMLDOM*`, `IStream`, `IActiveScript`, `IObjectSafety`, `IUri`, monikers), Wine helpers (`msxml_private.h`, list/array helpers, parser/xpath helpers), libxml2 and libxslt APIs for parse, dump, transform, and validation.
- Integration role: Backend for most node-type wrappers (`pi.c`, elements, attrs, etc.), provides child-list/map data consumed by `nodelist.c`/`nodemap.c`, bridges internal DOM ↔ libxml trees for transform/validate/select operations.
- Risks: Very complex ownership/refcount propagation (`owner`, `parent`, `refcount`) with recursive transfer/unlink logic; multiple `FIXME/E_NOTIMPL` branches; partial error handling comments; script-enabled XSLT (`msxsl:script`) has security/sandbox implications; namespace/whitespace behavior differences can cause compatibility edge cases.
- Study notes: Read in passes: (1) memory/ownership model, (2) mutation constraints (`domnode_is_valid_child_type`), (3) text/whitespace normalization paths, (4) serializer namespace stack behavior, (5) SAX parse pipeline, (6) transform pipeline including script binding and parameter quoting.

## `sources/gaming/wine/dlls/msxml3/nodelist.c`
- Purpose: Implements live `IXMLDOMNodeList` specifically for `childNodes` (not XPath selection lists).
- Important symbols/configuration: `xmlnodelist` object, `xmlnodelist_nextNode/reset/get_item/get_length`, lazy `IEnumVARIANT`, `DispatchEx` index dispatch via `DISPID_DOM_COLLECTION_BASE + idx`.
- Dependencies: `domnode` child linked-list traversal helpers, `create_node`, `create_enumvariant`, `init_dispex`.
- Integration role: Returned by `node_get_child_nodes()` in `node.c`; exposes live traversal semantics over `parent->children`.
- Risks: Iteration state (`current`) must stay coherent under tree mutation; negative/out-of-range indexes map to `S_FALSE`; COM dispatch/indexer behavior is permissive and may differ from strict MSXML edge cases.
- Study notes: Compare behavior to `selection.c` (snapshot/query-style list) when debugging app compatibility around `nextNode` and mutation during iteration.

## `sources/gaming/wine/dlls/msxml3/nodemap.c`
- Purpose: Generic `IXMLDOMNamedNodeMap` COM wrapper with pluggable behavior via `struct nodemap_funcs`.
- Important symbols/configuration: `xmlnodemap`, vtbl forwarding methods (`getNamedItem`, `setNamedItem`, qualified variants, iterator methods), `ISupportErrorInfo`, `DispatchEx` numeric index dispatch.
- Dependencies: Callback table provided by node-type-specific code (e.g., PI attributes in `pi.c`), `domnode_addref/release`, `create_enumvariant`.
- Integration role: Reusable map façade used by multiple node wrappers to expose attribute/child maps while centralizing COM plumbing.
- Risks: Correctness depends on each `nodemap_funcs` implementation; iterator semantics are delegated and can be incomplete; no deep validation in wrapper layer.
- Study notes: When behavior looks inconsistent across node types, inspect the concrete `nodemap_funcs` provider rather than this file first.

## `sources/gaming/wine/dlls/msxml3/parseerror.c`
- Purpose: Implements `IXMLDOMParseError2` object used to surface parse/validation errors.
- Important symbols/configuration: `parse_error_t`, getters for code/reason/srcText/line/linepos, constructor `create_parseError(...)`, `DispatchEx` integration.
- Dependencies: COM/BSTR memory management and `msxml_dispex`.
- Integration role: Returned by parsing/validation flows (for example from `node_validate` and document parse paths) as the structured error object.
- Risks: Several methods are `E_NOTIMPL` (`get_url`, `get_filepos`, XPath/all-errors APIs, parameters APIs), so consumers expecting full ParseError2 surface may fail.
- Study notes: Constructor stores passed BSTR pointers directly (no deep copy here), so ownership expectations at call sites are important when auditing memory safety.

## `sources/gaming/wine/dlls/msxml3/pi.c`
- Purpose: `IXMLDOMProcessingInstruction` wrapper over `struct domnode`, including PI-specific attribute-map behavior for XML declaration (`<?xml ...?>`).
- Important symbols/configuration: `dom_pi` COM object, standard DOM method forwarding to `node.c`, `dom_pi_attr_map` (`nodemap_funcs`) for PI attributes, `create_pi`.
- Dependencies: `node.c` APIs for nearly all semantics, `nodemap.c` via `create_nodemap`, `DispatchEx`.
- Integration role: Concrete node-type adapter that maps COM PI calls onto shared DOM backend; exposes pseudo-attributes for XML declaration target `"xml"`.
- Risks: Multiple PI map methods are stubs (`get/removeQualifiedItem`, `next_node`) and `put_nodeTypedValue`/`transformNodeToObject` are unimplemented; potential compatibility gaps for scripts relying on full PI DOM feature set.
- Study notes: Special-case behavior for target `"xml"` is central: `get_attributes` returns a map only then, aligning with declaration parsing in `node.c`.

## `sources/gaming/wine/dlls/msxml3/rsrc.rc`
- Purpose: Resource script embedding manifest for the DLL.
- Important symbols/configuration: `WINE_MANIFEST 24 msxml3.manifest`; makedep hint `/* @makedep: msxml3.manifest */`.
- Dependencies: Build/resource toolchain and manifest file.
- Integration role: Enables runtime manifest metadata for `msxml3` binary packaging/activation behavior.
- Risks: Minimal code risk; main risk is build/package mismatch if manifest path or resource ID changes.
- Study notes: Treat as build metadata, not runtime DOM logic.

