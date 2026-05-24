# Research: sources/gaming/wine/dlls/opcservices/opcservices.spec

Source group: `group-019317-ff12c8fa81b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/opcservices/Makefile.in`
- **Purpose:** Build recipe for `opcservices.dll` (Wine’s OPC services implementation).
- **Important symbols/configuration:** `MODULE=opcservices.dll`; `SOURCES` include `compress.c`, `factory.c`, `opcservices.idl`, `package.c`, `uri.c`; ZIP support is wired through `$(ZLIB_PE_LIBS)`/`$(ZLIB_PE_CFLAGS)`.
- **Dependencies:** `uuid`, `ole32`, `advapi32`, `urlmon`, `xmllite`, `oleaut32`, zlib.
- **Integration role:** Declares the compilation/link boundary of the whole OPC component.
- **Risks:** Tight coupling to COM/XML/urlmon/zlib APIs; build/runtime behavior depends on imported DLL availability and ABI correctness.
- **Study notes:** Use this file as the module map: factory/COM entry points (`factory.c`), ZIP writer (`compress.c`), package object model + serialization (`package.c`), URI wrapper (`uri.c`).

## `sources/gaming/wine/dlls/opcservices/compress.c`
- **Purpose:** ZIP archive writer used by OPC package serialization; supports ZIP32 and ZIP64 output.
- **Important symbols/configuration:** `struct zip_archive`, `struct zip_file`; `compress_create_archive()`, `compress_add_file()`, `compress_finalize_archive()`, `compress_release_archive()`; `USE_DATA_DESCRIPTOR` is always used; zlib `deflateInit2(..., -MAX_WBITS, ...)` writes raw deflate payload.
- **Dependencies:** COM `IStream`, `RtlComputeCrc32`, `GetSystemTimeAsFileTime`/`FileTimeToDosDateTime`, zlib `deflate*`, helper `opc_array_reserve()`.
- **Integration role:** Called by `opc_package_write()` to append part payloads + XML metadata and then emit central directory records.
- **Risks:** Filename conversion uses `CP_ACP` (not UTF-8 flagging), which can break non-ASCII interoperability; ZIP64 extra-field length/value handling should be reviewed carefully; no read/decompression path (write-only implementation).
- **Study notes:** Header structs are `#pragma pack(push,2)` to match on-disk ZIP layouts; central directory is emitted only at finalize, after all per-file data descriptors.

## `sources/gaming/wine/dlls/opcservices/factory.c`
- **Purpose:** Implements class factory and `IOpcFactory`; also provides a file-backed `IStream`.
- **Important symbols/configuration:** `opc_filestream_*` vtable methods; `opc_factory_*` methods (`CreatePackageRootUri`, `CreatePartUri`, `CreateStreamOnFile`, `CreatePackage`, `WritePackageToStream`); `DllGetClassObject` returns class factory for `CLSID_OpcFactory`.
- **Dependencies:** COM/OLE (`IClassFactory`, `IOpcFactory`), URI APIs (`CreateUri`, `CoInternetCombineIUri`), Win32 file APIs (`CreateFileW`, `ReadFile`, `WriteFile`, `SetFilePointerEx`), downstream package/uri helpers.
- **Integration role:** Main public entry into this DLL; creates package objects and dispatches writes to `opc_package_write()`.
- **Risks:** Many `IStream` methods are stubs (`E_NOTIMPL`), read-path factory method is stub (`ReadPackageFromStream`), signature manager creation is stub, and file stream opens with share mode `0` (exclusive).
- **Study notes:** `IOpcFactory` object is singleton-like (`AddRef/Release` return constants), while file streams are real refcounted heap objects.

## `sources/gaming/wine/dlls/opcservices/opc_private.h`
- **Purpose:** Internal shared declarations for opcservices implementation files.
- **Important symbols/configuration:** `opc_array_reserve()` growth helper; core internal type `struct opc_uri`; prototypes for package/URI/compress creation and write functions.
- **Dependencies:** `msopc.h`, `stdbool.h`, Wine/Windows base types.
- **Integration role:** Cross-file contract layer tying `factory.c`, `package.c`, `uri.c`, and `compress.c` together.
- **Risks:** Capacity helper correctness is central to dynamic arrays (`parts`, `relationships`, ZIP file list); misuse would propagate memory errors broadly.
- **Study notes:** This header is the quickest way to trace module-level APIs and object ownership flow.

## `sources/gaming/wine/dlls/opcservices/opcservices.idl`
- **Purpose:** IDL bridge for OPC COM types with Wine registration generation.
- **Important symbols/configuration:** `#pragma makedep register`; includes `msopc.idl`.
- **Dependencies:** `msopc.idl` type library definitions.
- **Integration role:** Ensures build-time COM metadata/proxy registration plumbing is generated for the DLL.
- **Risks:** Very thin file; behavior is mostly inherited from upstream `msopc.idl`.
- **Study notes:** Treat as build metadata glue, not business logic.

## `sources/gaming/wine/dlls/opcservices/opcservices.spec`
- **Purpose:** Export table declaration for the DLL entry points.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/spec system and corresponding function implementations.
- **Integration role:** Defines externally visible COM server hooks.
- **Risks:** If exported symbols are missing or stubbed elsewhere, COM activation/registration can partially work or fail at runtime.
- **Study notes:** Use together with `factory.c` to understand class activation surface.

## `sources/gaming/wine/dlls/opcservices/package.c`
- **Purpose:** Core in-memory OPC object model (package/parts/relationships/enumerators/content streams) plus serialization to ZIP package.
- **Important symbols/configuration:** `struct opc_package`, `opc_part_set`, `opc_relationship_set`, enumerator types, `opc_content_stream`; creation/query methods for `IOpcPackage`, `IOpcPartSet`, `IOpcRelationshipSet`; write pipeline `opc_package_write()`.
- **Dependencies:** COM interfaces from `msopc.h`, XML writer (`IXmlWriter`/`CreateXmlWriter`), HGLOBAL streams, URI APIs, random ID (`RtlGenRandom`), linked-list helpers, compression module (`compress_*`).
- **Integration role:** Implements most OPC behavior exposed by factory; emits `[Content_Types].xml`, relationship `.rels` parts, and all package parts into ZIP.
- **Risks:** Significant API surface remains stubbed (`DeletePart`, `DeleteRelationship`, relationship filtering/content-stream APIs, many stream methods); content stream seek/write semantics need careful validation (overwrite/position edge cases); generated relationship IDs only do single collision check with no retry.
- **Study notes:** Serialization order is: content types -> package rels -> each part -> part rels -> central directory finalize; collection-change detection uses GUID snapshots in enumerators.

## `sources/gaming/wine/dlls/opcservices/uri.c`
- **Purpose:** `IOpcUri`/`IOpcPartUri` wrapper around `IUri` with OPC-specific relationship-part behavior.
- **Important symbols/configuration:** `struct opc_uri`; mostly forwarded `IUri` property methods; OPC methods `GetRelationshipsPartUri`, `CombinePartUri`, `GetSourceUri`, `IsRelationshipsPartUri`; constructors `opc_part_uri_create()` and `opc_root_uri_create()`.
- **Dependencies:** `IUri` and `urlmon` URI combine/create APIs, internal `opc_private.h`.
- **Integration role:** Supplies URI objects used by package/part/relationship APIs and by serialization naming logic.
- **Risks:** Several OPC URI operations are stubbed (`GetRelativeUri`, `ComparePartUri`); relationship-part path derivation is string-manipulation-heavy and should be fuzzed for edge paths; root-uri init error path merits close review.
- **Study notes:** `opc_part_uri_get_rels_uri()` encodes OPC relationship-part naming convention (`/_rels/... .rels`) and also detects “already a rels part” by returning `NULL` in that case.

