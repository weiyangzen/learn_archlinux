# Research: sources/desktop/glib/girepository/gitypelib-internal.h

Source group: `group-009820-35c51ae2cc1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/girepository/girparser.c`
- **Purpose:** Core GIR XML parser that builds `GIIrModule` IR nodes from `.gir` files using a two-pass `GMarkup` state machine.
- **Important symbols/config:**
  - `SUPPORTED_GIR_VERSION "1.2"` hard-gates accepted `<repository version=...>`.
  - `GIIrParser` stores include paths, `GI_GIR_PATH`, parsed-module cache, debug log mask.
  - `ParseState` + `ParseContext` drive parsing, node stacking, alias/type resolution, passthrough handling.
  - First pass (`firstpass_parser`) collects aliases and pointer/disguised-structure markers; second pass builds full IR.
  - Type parsing: `parse_type_internal()`, `parse_basic()`, alias resolution, container generics (`GLib.List`, `HashTable`, arrays).
- **Dependencies:** GLib (`GMarkup`, collections, string/utils), internal IR/node/module APIs (`girnode-private.h`, `gitypelib-internal.h`, `girparser-private.h`).
- **Integration role:** Entry point for loading GIR metadata (`gi_ir_parser_parse_file/string`), include resolution (`locate_gir()`, `parse_include()`), and dependency graph construction for downstream typelib generation/repository usage.
- **Risks/edge cases:**
  - Strict version check may reject valid-but-different GIR revisions.
  - `start_member()` does not validate missing `value` before `parse_value(value)`; potential null dereference.
  - Many schema rules are hardcoded; parser/writer attribute name drift can break roundtrip compatibility.
  - Unknown elements go passthrough with warnings; useful for forwards-compatibility but can silently drop semantics.
- **Study notes:** Track parser expectations for attribute names (`glib:*`, `transfer-ownership`, async metadata) against writer output and typelib blob fields; this file is the schema truth for accepted GIR input.

---

### `sources/desktop/glib/girepository/girwriter-private.h`
- **Purpose:** Private declaration of GIR writer API.
- **Important symbols/config:** `gi_ir_writer_write(GIRepository*, filename, ns, needs_prefix, show_all)`.
- **Dependencies:** `glib.h`, public `girepository.h`.
- **Integration role:** Internal bridge from loaded `GIRepository` metadata back to GIR XML emission.
- **Risks:** Private header exposes only one function; behavior/contracts are defined entirely in `girwriter.c`.
- **Study notes:** Keep signature synchronized with call sites; `needs_prefix`/`show_all` semantics matter for output path and debug-detail fidelity.

---

### `sources/desktop/glib/girepository/girwriter.c`
- **Purpose:** Serializes repository introspection data (`GIBaseInfo` graph) into GIR XML.
- **Important symbols/config:**
  - `Xml` / `XmlElement` mini XML emitter (`xml_start_element`, `xml_end_element`, escaped output via `g_markup_vprintf_escaped`).
  - Per-type writers: `write_type_info`, `write_function_info`, `write_object_info`, `write_interface_info`, etc.
  - `gi_ir_writer_write()` emits `<repository>`, includes, namespace, then iterates all infos in namespace.
- **Dependencies:** GIRepository public API (`gi_*_info_*`), internal baseinfo checks, GLib/GObject, stdio.
- **Integration role:** Reverse path of parser/typelib loading: produces textual GIR from loaded typelib metadata for tooling, inspection, or regeneration.
- **Risks/edge cases:**
  - Output schema mismatches parser expectations in multiple places (for example repository version `"1.0"` vs parser requiring `"1.2"`, several `glib:*` attribute name differences).
  - `needs_prefix` computes `full_filename` but opens `filename` directly (`g_fopen(filename, "we")`), likely path bug.
  - `write_field_info()` prints `offset` without leading space when `show_all`, producing malformed attribute concatenation.
  - Manual XML formatting increases risk of subtle malformed output.
- **Study notes:** Validate roundtrip `writer -> parser` with strict tests; compare emitted attribute names against `girparser.c` handlers before relying on generated GIR interchange.

---

### `sources/desktop/glib/girepository/gisignalinfo.c`
- **Purpose:** Runtime accessor implementation for signal metadata blobs in typelibs.
- **Important symbols/config:**
  - `gi_signal_info_get_flags()` maps `SignalBlob` bitfields to `GSignalFlags`.
  - `gi_signal_info_get_class_closure()` resolves associated vfunc via container interface info.
  - `gi_signal_info_true_stops_emit()` exposes `true_stops_emit`.
  - `gi_signal_info_class_init()` sets `GI_INFO_TYPE_SIGNAL`.
- **Dependencies:** `GIRealInfo`, `SignalBlob` layout from `gitypelib-internal.h`, interface/vfunc accessors.
- **Integration role:** Consumer-facing typed view over raw typelib signal blobs.
- **Risks:** Assumes blob layout/version correctness; invalid offsets or corrupted typelibs propagate to wrong flags/closure resolution.
- **Study notes:** Useful reference for how `SignalBlob` flags are interpreted by runtime consumers (not just stored).

---

### `sources/desktop/glib/girepository/gisignalinfo.h`
- **Purpose:** Public-ish API surface for `GISignalInfo` querying.
- **Important symbols/config:**
  - Type/cast macros: `GI_TYPE_SIGNAL_INFO`, `GI_SIGNAL_INFO`, `GI_IS_SIGNAL_INFO`.
  - APIs: `gi_signal_info_get_flags()`, `gi_signal_info_get_class_closure()`, `gi_signal_info_true_stops_emit()`.
  - Include guards enforce inclusion through `<girepository.h>`.
- **Dependencies:** GObject type system, `gitypes.h`.
- **Integration role:** Contract consumed by bindings/tools querying signal metadata.
- **Risks:** ABI/macros are stable-facing; changes ripple to all consumers.
- **Study notes:** Pair with `gisignalinfo.c` and `SignalBlob` docs for full semantic mapping.

---

### `sources/desktop/glib/girepository/gistructinfo.c`
- **Purpose:** Runtime accessor implementation for struct metadata (`StructBlob`) in typelibs.
- **Important symbols/config:**
  - Field/method counts and retrieval (`gi_struct_info_get_n_fields/get_field/find_field`, `get_n_methods/get_method/find_method`).
  - `gi_struct_get_field_offset()` calculates variable offsets accounting for embedded callback blobs.
  - Metadata accessors: size, alignment, foreign, gtype-struct status, copy/free functions.
  - `gi_struct_info_class_init()` sets `GI_INFO_TYPE_STRUCT`.
- **Dependencies:** `GIRealInfo`, `Header`, `StructBlob`, `FieldBlob` from typelib internals; base info constructor/find utilities.
- **Integration role:** Critical decoder for struct slices inside variable-size blob regions.
- **Risks:** Offset math is sensitive to header blob-size fields; malformed typelibs can produce invalid reads if validation is bypassed.
- **Study notes:** Good exemplar of “walk by blob sizes, not C struct sizeof” compatibility strategy.

---

### `sources/desktop/glib/girepository/gistructinfo.h`
- **Purpose:** API declaration for struct metadata inspection.
- **Important symbols/config:** Type macros plus struct query APIs (fields/methods/size/alignment/foreign/gtype-struct/copy/free).
- **Dependencies:** `gitypes.h`, include-through enforcement.
- **Integration role:** Stable lookup surface for language bindings and tooling.
- **Risks:** API semantics rely on proper typelib validation and lifetime management (`BaseInfo.unref`).
- **Study notes:** Transfer annotations in comments are important for binding generators.

---

### `sources/desktop/glib/girepository/gitypeinfo.c`
- **Purpose:** Runtime type metadata decoder and pointer-stuffing conversion helpers.
- **Important symbols/config:**
  - Type shape accessors: `gi_type_info_is_pointer`, `get_tag`, `get_param_type`, `get_interface`.
  - Array metadata: length index, fixed size, zero-terminated, array type.
  - Storage-type normalization for enums/flags: `gi_type_info_get_storage_type`.
  - Data-structure interop helpers:
    - `gi_type_tag_argument_from_hash_pointer` / `..._hash_pointer_from_argument`
    - `gi_type_info_argument_from_hash_pointer` / `..._from_argument`
- **Dependencies:** `SimpleTypeBlob`, `InterfaceTypeBlob`, `ParamTypeBlob`, `ArrayTypeBlob`, and `GIRealInfo`.
- **Integration role:** Central decoder between raw type blobs and high-level introspection semantics; also used for safe conversion to/from `gpointer`-stuffed container values.
- **Risks:**
  - Distinguishing inline simple type vs out-of-line blob depends on reserved bits; format drift here is high impact.
  - Unsupported storage types in pointer-stuffing path log critical and fall back to pointer, which can hide misuse.
- **Study notes:** This file is key to understanding ABI interpretation rules used by bindings at runtime.

---

### `sources/desktop/glib/girepository/gitypeinfo.h`
- **Purpose:** Public API/macro declarations for type metadata inspection and conversions.
- **Important symbols/config:**
  - Type macros: `GI_TYPE_TYPE_INFO`, `GI_TYPE_INFO`, `GI_IS_TYPE_INFO`.
  - Classification macros: `GI_TYPE_TAG_IS_BASIC`, `GI_TYPE_TAG_IS_NUMERIC`, `GI_TYPE_TAG_IS_CONTAINER`.
  - Accessor and conversion function declarations matching `gitypeinfo.c`.
- **Dependencies:** `gitypes.h`.
- **Integration role:** Binding/tool contract for traversing callable/field/property/constant type signatures.
- **Risks:** Macro predicates encode semantic assumptions about tag ranges; enum changes require synchronized macro updates.
- **Study notes:** Treat this header as consumer contract; implementation details live in blob parsing code.

---

### `sources/desktop/glib/girepository/gitypelib-internal.h`
- **Purpose:** Authoritative internal spec for binary typelib layout, blob structs, and internal lookup/validation APIs.
- **Important symbols/config:**
  - Format constants/history: `GI_IR_MAGIC`, major/minor compatibility notes.
  - Core layout structs: `Header`, `DirEntry`, `Section`, all blob structs (`FunctionBlob`, `StructBlob`, `SignalBlob`, `VFuncBlob`, etc.).
  - Type encoding unions/structs: `SimpleTypeBlob`, `InterfaceTypeBlob`, `ArrayTypeBlob`, `ParamTypeBlob`.
  - Runtime container: `_GITypelib` with mapped bytes, module refs, library search paths.
  - Internal helpers: dir-entry lookups, string accessor macro, validation (`gi_typelib_validate`), hash builder/search.
- **Dependencies:** GLib/GModule, repository internal types.
- **Integration role:** Shared binary contract used by parsers/loaders/accessors (`gi*_info.c`) and validators; this is the backbone of all runtime introspection decoding.
- **Risks:**
  - Bitfield/packing assumptions are compiler/ABI sensitive; must remain consistent with on-disk format.
  - Any blob-size or flag interpretation mismatch can corrupt all higher-level metadata reads.
- **Study notes:** Start here when auditing binary compatibility, parser/accessor bugs, or adding new metadata fields; it defines canonical wire format expectations.

