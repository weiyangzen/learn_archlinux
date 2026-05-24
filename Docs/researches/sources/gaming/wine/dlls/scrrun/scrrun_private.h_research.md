# Research: sources/gaming/wine/dlls/scrrun/scrrun_private.h

Source group: `group-019411-a63891d95298`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/scrrun/Makefile.in`
- **Purpose:** Build recipe for Wine’s `scrrun.dll` (Scripting Runtime implementation).
- **Key config:** `MODULE=scrrun.dll`, `IMPORTLIB=scrrun`, `EXTRADLLFLAGS=-Wb,--prefer-native`, `VER_PRODUCTVERSION=5,8,7600,16385`.
- **Inputs:** Compiles `dictionary.c`, `filesystem.c`, `scrrun.c`, `scrrun.idl`, `scrrun.rc`.
- **Dependencies:** Links against `uuid`, `oleaut32`, `version`, `advapi32`, `kernelbase`.
- **Integration role:** Ties COM implementation, IDL-generated type data, and registry resource into one DLL.
- **Risks/study notes:** `--prefer-native` can alter behavior in mixed native/builtin environments; version pin may matter for app compatibility checks.

### `sources/gaming/wine/dlls/scrrun/dictionary.c`
- **Purpose:** COM `IDictionary` implementation for `Scripting.Dictionary`.
- **Core symbols:** `struct dictionary`, `struct keyitem_pair`, `struct dictionary_enum`; vtables `dictionary_vtbl`, `dictenumvtbl`; factory `Dictionary_CreateInstance`.
- **Design:** Dual-list storage (global insertion-order list + per-bucket list) preserves enumeration order while enabling hashed lookup (`BUCKET_COUNT=509`, `DICT_HASH_MOD=1201`).
- **Key behavior:** Supports string/pointer/numeric/empty/null keys, compare modes (`BinaryCompare`, `TextCompare`, `DatabaseCompare`), `HashVal` dispatch method, and `_NewEnum`.
- **Dependencies:** Heavy OLE Automation (`VARIANT`, `SAFEARRAY`, `ITypeInfo`), Wine list utilities, helper APIs from `scrrun.c`/`scrrun_private.h`.
- **Integration role:** Supplies one of two main creatable COM classes exposed by `DllGetClassObject`.
- **Risks/study notes:** Numeric equality coerces to `VT_R4` (precision edge cases); many key types intentionally rejected; enumerator notifier logic is critical to avoid invalid iteration state after removals.

### `sources/gaming/wine/dlls/scrrun/filesystem.c`
- **Purpose:** Implements `IFileSystem3` ecosystem (`Drive`, `Folder`, `File`, collections, and `TextStream`).
- **Core symbols:** `filesys_vtbl`, object structs (`filesystem`, `drive`, `folder`, `file`, `textstream`), creation helpers (`create_*`), `DoOpenPipeStream`.
- **Implemented areas:** Path helpers, existence checks, get/copy/move/delete file/folder operations, drive enumeration, metadata access, text file open/read/write with ANSI/Unicode handling and BOM logic.
- **Partially implemented/stubs:** Many members return `E_NOTIMPL` (e.g., several `Drive`, `Folder`, `File`, pipe stream read APIs, `GetStandardStream`).
- **Dependencies:** Win32 file APIs (`FindFirstFileW`, `CopyFileW`, `MoveFileW`, etc.), `pathcch`, `oleaut32`, `ntsecapi` (`RtlGenRandom`), typeinfo dispatch support.
- **Integration role:** Main implementation backing `Scripting.FileSystemObject` plus non-creatable sub-objects returned through methods/enumerators.
- **Risks/study notes:** Extensive `MAX_PATH`-bounded stack buffers; static singleton `filesystem` with non-owning `AddRef/Release` semantics; recursive delete/copy logic needs careful edge-case review (wildcards, attributes, long paths, error mapping).

### `sources/gaming/wine/dlls/scrrun/scrrun.c`
- **Purpose:** DLL entrypoint glue: class factories, type library/typeinfo caching, `IProvideClassInfo` helper, and `DllGetClassObject`.
- **Core symbols:** `FileSystemFactory`, `DictionaryFactory`, `get_typeinfo()`, `init_classinfo()`, `DllMain()`, `DllGetClassObject()`.
- **Dependencies:** COM/OLE (`IClassFactory`, `ITypeLib`, `ITypeInfo`), `LoadRegTypeLib(LIBID_Scripting,1.0)`.
- **Integration role:** Central dispatcher that connects CLSIDs to `FileSystem_CreateInstance` and `Dictionary_CreateInstance`.
- **Risks/study notes:** Global cached typelib/typeinfo lifetime handled at process detach; factory refcount methods are constant/non-owning (typical Wine pattern but nonstandard vs heap-backed factories).

### `sources/gaming/wine/dlls/scrrun/scrrun.idl`
- **Purpose:** Authoritative COM contract for the Scripting library (`library Scripting`, version 1.0).
- **Key definitions:** Enums (`CompareMethod`, `IOMode`, `Tristate`, `FileAttribute`, etc.), interfaces (`IDictionary`, `IFileSystem3`, `IFile`, `IFolder`, collections, `ITextStream`), coclasses/CLSIDs/progids.
- **Compatibility details:** Defines missing control error codes via `cpp_quote`; explicit DISPIDs and automation signatures.
- **Dependencies:** Imports standard COM IDLs (`unknwn`, `objidl`, `oaidl`, `stdole2.tlb`).
- **Integration role:** Drives generated proxy/type metadata and runtime `ITypeInfo` dispatch behavior used across C implementations.
- **Risks/study notes:** Contract includes interfaces/coclasses not fully implemented in C (notably `IScriptEncoder`/`Encoder` paths and several method stubs), so API surface exceeds behavior.

### `sources/gaming/wine/dlls/scrrun/scrrun.rc`
- **Purpose:** Resource script embedding registry script into DLL resources.
- **Key symbol:** `1 WINE_REGISTRY scrrun.rgs`.
- **Integration role:** Enables registration/unregistration routines to apply `.rgs` data.
- **Dependencies:** `scrrun.rgs` file.
- **Risks/study notes:** Minimal file; behavior impact is entirely from referenced `.rgs` contents.

### `sources/gaming/wine/dlls/scrrun/scrrun.rgs`
- **Purpose:** Registry script fragment affecting file associations.
- **Key entries:** `HKCR` `ForceRemove '.js'='JSFile'` and `ForceRemove '.vbs'='VBSFile'`.
- **Integration role:** Applied via resource-driven registration; manipulates script extension associations.
- **Risks/study notes:** Association changes are sensitive; `ForceRemove` semantics can be disruptive if used outside intended Wine registration context.

### `sources/gaming/wine/dlls/scrrun/scrrun.spec`
- **Purpose:** Wine export specification for `scrrun.dll`.
- **Exports:** `DllGetClassObject`, `DllCanUnloadNow`, `DllRegisterServer`, `DllUnregisterServer`, `DoOpenPipeStream`; `DLLGetDocumentation` marked stub.
- **Integration role:** Defines ABI-visible entrypoints and private visibility where applicable.
- **Risks/study notes:** Exported but stubbed paths may satisfy load-time expectations while failing at runtime for callers expecting full behavior.

### `sources/gaming/wine/dlls/scrrun/scrrun_private.h`
- **Purpose:** Internal shared declarations across `scrrun` C files.
- **Key symbols:** `FileSystem_CreateInstance`, `Dictionary_CreateInstance`, `tid_t` enum, `get_typeinfo()`, `struct provideclassinfo`, `init_classinfo()`.
- **Dependencies:** COM types (`IProvideClassInfo`, `IUnknown`, `GUID`, `ITypeInfo`).
- **Integration role:** Common contract linking class factories, dispatch/typeinfo plumbing, and class-info exposure.
- **Risks/study notes:** `tid_t` ordering must stay aligned with `tid_ids[]` in `scrrun.c`; mismatch would break dispatch/typeinfo resolution.

