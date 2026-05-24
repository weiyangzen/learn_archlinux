# Research: sources/gaming/wine/dlls/fusion/fusionpriv.h

Source group: `group-018834-398a71171ec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/fusion/Makefile.in`
- **Purpose:** Build definition for `fusion.dll` (Wine’s .NET Fusion/assembly manager shim).
- **Key configuration:** `MODULE = fusion.dll`; imports `bcrypt`, `dbghelp`, `shlwapi`, `version`, `user32`; product version metadata `4,6,1590,0`.
- **Compilation unit map:** wires `asmcache.c`, `asmenum.c`, `asmname.c`, `assembly.c`, `fusion.c` into one DLL.
- **Integration role:** Declares the runtime link surface needed by parsing/hashing/path and Win32 helper logic used in the implementation.
- **Risk notes:** Import set implicitly documents hard dependencies; missing/mismatched import behavior can break runtime loading.
- **Study notes:** Good index file to understand module boundaries before reading implementation files.

## `sources/gaming/wine/dlls/fusion/asmcache.c`
- **Purpose:** Implements `IAssemblyCache` and partial `IAssemblyCacheItem` for install/uninstall/query of GAC assemblies.
- **Important symbols:** `IAssemblyCacheImpl`, `CreateAssemblyCache`, `IAssemblyCacheImpl_InstallAssembly`, `_UninstallAssembly`, `_QueryAssemblyInfo`, `create_full_path`, `get_assembly_directory`, `copy_file`.
- **Dependencies:** COM-style Fusion interfaces (`fusion.h`), internal parser helpers from `fusionpriv.h` (`assembly_*`), Win32 file APIs, mutex synchronization, and `CreateAssemblyEnum`/`CreateAssemblyNameObject`.
- **Integration role:** Core mutating layer over filesystem-backed GAC layout; consumes parsed manifest metadata from `assembly.c` and lookup/enumeration from `asmenum.c`/`asmname.c`.
- **Risks:** Many stubs (`CreateAssemblyScavenger`, `IAssemblyCacheItem` stream/commit/abort); `pRefData` unsupported in uninstall; silent best-effort directory cleanup; partial compatibility vs native Fusion semantics.
- **Study notes:** Installation path rules split by CLR version (`v4.0.30319` vs legacy) and architecture (`GAC_MSIL`, `_32`, `_64`) are central behavior.

## `sources/gaming/wine/dlls/fusion/asmenum.c`
- **Purpose:** Implements `IAssemblyEnum` and GAC filesystem enumeration/sorting.
- **Important symbols:** `IAssemblyEnumImpl`, `CreateAssemblyEnum`, `enumerate_gac`, `enum_gac_assemblies`, `build_file_mask`, `compare_assembly_names`, `insert_assembly`.
- **Dependencies:** `GetCachePath` from `fusion.c`, `IAssemblyName` APIs from `asmname.c`, Wine list utilities (`wine/list.h`), Win32 file enumeration APIs.
- **Integration role:** Read-path counterpart to cache install/remove; discovers and returns assembly names/paths for callers like `QueryAssemblyInfo` and uninstall flows.
- **Risks:** Uses directory naming conventions as truth (fragile if layout diverges); `Clone` is unimplemented; culture comparison marked FIXME; behavior depends on architecture-specific probing order.
- **Study notes:** It enumerates both `ASM_CACHE_ROOT_EX` (`Microsoft.NET\assembly`) and `ASM_CACHE_ROOT` (`assembly`) trees, supporting mixed-era GAC layouts.

## `sources/gaming/wine/dlls/fusion/asmname.c`
- **Purpose:** Implements `IAssemblyName` parsing, property access, display-name formatting, and equality checks.
- **Important symbols:** `IAssemblyNameImpl`, `CreateAssemblyNameObject`, `parse_display_name`, `parse_version`, `parse_pubkey`, `parse_procarch`, `IAssemblyName_GetPath`/`SetPath`.
- **Dependencies:** Fusion COM contracts (`fusion.h`), internal helpers/macros (`fusionpriv.h`), Win32 string APIs.
- **Integration role:** Canonical assembly identity object used across cache operations and enumeration matching.
- **Risks:** Several stubs (`SetProperty`, `Finalize`, `Clone`); strict parser can reject loosely formatted names; likely bug in `GetName` when no name (`lpcwBuffer[0] = 0` instead of writing to output buffer).
- **Study notes:** Equality is flag-driven and only compares fields if present on both sides, which can make partial names match more broadly than expected.

## `sources/gaming/wine/dlls/fusion/assembly.c`
- **Purpose:** Low-level parser for managed PE/CLR metadata used to extract assembly identity and file list.
- **Important symbols:** `ASSEMBLY` struct, `assembly_create/release`, `parse_pe_header`, `parse_clr_metadata`, `parse_clr_tables`, `get_table_size`, `assembly_get_name/version/pubkey_token/runtime_version/external_files/architecture`.
- **Dependencies:** PE/CLR headers (`corhdr.h`), `dbghelp` image helpers (`ImageNtHeader`, `ImageRvaToVa`), `bcrypt` SHA-1 hashing, mapped-file Win32 APIs.
- **Integration role:** Feeds `asmcache.c` with manifest-derived identity (name/version/token/runtime/arch) and sidecar file list for GAC install.
- **Risks:** Complex metadata table-size logic includes many `FIXME` token cases; malformed binaries may expose parser edge cases; metadata version pointer lifetime tied to mapped image.
- **Study notes:** Public key token is computed via SHA-1 then reversed-last-8-bytes convention, matching .NET token derivation.

## `sources/gaming/wine/dlls/fusion/fusion.c`
- **Purpose:** Entry points for exported Fusion APIs not tied to specific COM object files, especially cache path resolution.
- **Important symbols:** `InitializeFusion`, `ClearDownloadCache`, `CopyPDBs`, `CreateInstallReferenceEnum`, `CreateApplicationContext`, `GetCachePath`, internal `get_corversion`.
- **Dependencies:** Win32 loader (`LoadLibraryA`, `GetProcAddress`) for `mscoree!GetCORVersion`; filesystem path base via `GetWindowsDirectoryW`.
- **Integration role:** Shared helper surface; `GetCachePath` is consumed by `asmenum.c` and likely external callers.
- **Risks:** Multiple APIs are stubs returning `E_NOTIMPL`; download cache path unsupported; behavior variance based on presence/behavior of `mscoree.dll`.
- **Study notes:** `GetCachePath` handles `ASM_CACHE_ROOT`/`ROOT_EX`/`GAC`/`ZAP` and returns required length via `pcchPath` like standard Win32 buffer patterns.

## `sources/gaming/wine/dlls/fusion/fusion.spec`
- **Purpose:** Export table/specification for `fusion.dll` Wine entry points.
- **Important symbols/config:** Marks implemented `stdcall` exports (e.g., `CreateAssemblyCache`, `CreateAssemblyEnum`, `CreateAssemblyNameObject`, `GetCachePath`) and explicit stubs (`CreateHistoryReader`, `PreBindAssembly`, etc.).
- **Dependencies:** Must stay aligned with C implementations/signatures to avoid ABI mismatch.
- **Integration role:** Contract boundary between Wine loader/callers and this DLL.
- **Risks:** Stubbed exports may satisfy linkage but fail functionality at runtime for apps expecting full Fusion.
- **Study notes:** Useful checklist to track implementation coverage vs native Fusion API surface.

## `sources/gaming/wine/dlls/fusion/fusionpriv.h`
- **Purpose:** Private internal header for Fusion implementation: CLR metadata structs, parser-related constants, assembly helper prototypes.
- **Important symbols:** `METADATAHDR`, `METADATATABLESHDR`, CLR table structs, `ASSEMBLY` forward decl and `assembly_*` APIs, `token_to_str`, token length macros.
- **Dependencies:** Win32 base types and version structures; consumed by most C files in this module.
- **Integration role:** Shared internal schema enabling `assembly.c` parsing and higher-level cache/name/enum logic to interoperate.
- **Risks:** Packed-struct correctness is architecture/compiler-sensitive; typos like `PublickKeyOrToken` reflect potential maintenance hazards; any mismatch with CLR metadata layout breaks parsing.
- **Study notes:** This file is the internal data-model backbone; understanding it makes `assembly.c` table walking much easier.

