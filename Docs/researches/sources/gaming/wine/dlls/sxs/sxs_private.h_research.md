# Research: sources/gaming/wine/dlls/sxs/sxs_private.h

Source group: `group-019496-05b8365121c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/sxs/Makefile.in`
- **Purpose:** Build definition for Wine’s `sxs.dll` module and its import library `sxs`.
- **Important symbols/configuration:** `MODULE = sxs.dll`, `IMPORTLIB = sxs`, `SOURCES = cache.c name.c sxs.c`.
- **Dependencies:** Links against `oleaut32` and `ole32`; these are needed by COM/XML-heavy code in `cache.c` and `name.c`.
- **Integration role:** Wires the SxS implementation units into a single DLL and exposes the corresponding import library for other Wine components.
- **Risks:** `EXTRADLLFLAGS = -Wb,--prefer-native` can change behavior if native Windows `sxs` is present, potentially masking Wine implementation gaps during runtime/debugging.
- **Study notes:** Entry points are governed by `sxs.spec`; this file only controls build/link composition.

### `sources/gaming/wine/dlls/sxs/cache.c`
- **Purpose:** Implements `IAssemblyCache` operations (query/install/uninstall) and `SxspGenerateManifestPathOnAssemblyIdentity`.
- **Important symbols/configuration:**  
  - `struct cache` with COM vtable and process-wide mutex handle (`__WINE_SXS_CACHE_MUTEX__`).  
  - Path/name builders: `build_sxs_path`, `build_assembly_name`, `build_dll_path`, `build_manifest_filename`.  
  - XML parsing/install pipeline: `load_manifest` → `parse_assembly`/`parse_files` → `install_assembly` / `uninstall_assembly`.  
  - Exported constructor: `CreateAssemblyCache`.
- **Dependencies:** Win32 file APIs (`CopyFileW`, `DeleteFileW`, `CreateDirectoryW`, `GetFileAttributesW`), COM init, MSXML DOM (`IXMLDOMDocument`), Wine list helpers, `CreateAssemblyNameObject`/`get_name_attribute` from sibling code.
- **Integration role:** Core assembly-cache backend used by Fusion-style APIs in this DLL; translates assembly identities into WinSxS-style filesystem layout under `%WINDIR%\winsxs`.
- **Risks:**  
  - Multiple `FIXME` gaps (`CreateAssemblyCacheItem`, reserved method, weak installation checks, no transaction/rollback).  
  - Uses lowercasing/truncation/sanitization heuristics (`append_string`, `deadbeef` suffix) that may diverge from native behavior.  
  - Locking is process mutex-based but install/uninstall still has partial-failure windows.  
  - Some return codes are Win32 constants in `HRESULT`-typed flows, so error mapping consistency is delicate.
- **Study notes:** Most logic assumes `type` is `win32` or `win32-policy`; manifests are parsed minimally (only needed identity/file fields).

### `sources/gaming/wine/dlls/sxs/name.c`
- **Purpose:** Implements `IAssemblyName` parsing and formatting for display-name style assembly identities.
- **Important symbols/configuration:**  
  - `struct name` stores parsed attributes (`name`, `arch`, `token`, `type`, `version`, `language`).  
  - Escaping/unescaping helpers for XML-like entities (`escape`, `unescape`).  
  - Parser: `parse_displayname`; attribute accessor bridge: `get_name_attribute`.  
  - Exported API: `CreateAssemblyNameObject`.
- **Dependencies:** `winsxs.h` COM interface contracts, Win32 string APIs, `sxs_private.h` enum contract used by `cache.c`.
- **Integration role:** Canonical identity parser/provider used by cache/query/install code and manifest-path generation; it is the shared identity abstraction in this module.
- **Risks:**  
  - Large interface surface unimplemented (`SetProperty`, `GetProperty`, `Finalize`, `IsEqual`, `Clone`).  
  - `name_GetName` updates `*buflen` to `len + 3`, which looks nonstandard and could cause caller confusion.  
  - `parse_displayname` is strict and may reject variants native Fusion accepts.
- **Study notes:** This implementation only supports `CANOF_PARSE_DISPLAY_NAME`; any other flags return `E_INVALIDARG`.

### `sources/gaming/wine/dlls/sxs/sxs.c`
- **Purpose:** Implements `SxsLookupClrGuid`, resolving CLR class/surrogate metadata from activation contexts.
- **Important symbols/configuration:**  
  - Local structs mirroring activation-context blobs: `comclassredirect_data`, `clrclass_data`, `clrsurrogate_data`.  
  - Flags: `SXS_LOOKUP_CLR_GUID_USE_ACTCTX`, `...FIND_SURROGATE`, `...FIND_CLR_CLASS`; output flags `...IS_SURROGATE`/`...IS_CLASS`.  
  - Output contract struct: `SXS_GUID_INFORMATION_CLR`.
- **Dependencies:** Activation context APIs (`ActivateActCtx`, `FindActCtxSectionGuid`, `QueryActCtxW`, `ReleaseActCtx`, `DeactivateActCtx`) and memory/string ops.
- **Integration role:** Bridges COM activation-context metadata into caller-friendly CLR identity/type/version payloads used by higher-level consumers needing CLR redirection info.
- **Risks:**  
  - Assumes binary layout compatibility of internal redirection structs with actctx section data.  
  - `ReleaseActCtx(guid_info.hActCtx)` is called unconditionally; safety depends on API behavior with null/unset handles.  
  - Caller must provide correctly sized output buffer; failure path relies on `buffer_len_required`.
- **Study notes:** Function supports both explicit actctx usage and ambient context lookup; class/surrogate resolution is mutually pruned based on first successful lookup.

### `sources/gaming/wine/dlls/sxs/sxs.spec`
- **Purpose:** Declares exported stdcall entry points for `sxs.dll`.
- **Important symbols/configuration:** Exports `CreateAssemblyCache`, `CreateAssemblyNameObject`, `SxsLookupClrGuid`, `SxspGenerateManifestPathOnAssemblyIdentity`.
- **Dependencies:** Must match implementation signatures in `cache.c`/`name.c`/`sxs.c`.
- **Integration role:** ABI surface exposed to Wine/Windows consumers; ties build output to runtime callable exports.
- **Risks:** Signature drift between `.spec` and C implementations would cause runtime breakage.
- **Study notes:** Export set is minimal and focused on assembly identity/cache and CLR GUID lookup functionality.

### `sources/gaming/wine/dlls/sxs/sxs_private.h`
- **Purpose:** Internal shared header for assembly-name attribute IDs and accessor function declaration.
- **Important symbols/configuration:** `enum name_attr_id` and `get_name_attribute(IAssemblyName *, enum name_attr_id)`.
- **Dependencies:** Couples `name.c` producer and `cache.c` consumer via stable attribute ID mapping.
- **Integration role:** Prevents duplication of attribute-selection logic across translation units.
- **Risks:** Enum/order changes are ABI-internal but behavior-critical; mismatch would silently route wrong attributes.
- **Study notes:** Very small but central contract layer for cross-file identity handling.

