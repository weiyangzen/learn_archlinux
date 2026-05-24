# Research: sources/gaming/wine/programs/wscript/ihost_dispid.h

Source group: `group-020470-f18689dbc971`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/wscript/Makefile.in`
- **Purpose:** Build recipe for Wine’s `wscript.exe` program.
- **Important configuration:** `MODULE = wscript.exe`, GUI/unicode linker flags `-mwindows -municode`.
- **Dependencies:** Links against `uuid`, `shell32`, `oleaut32`, `ole32`, `user32`, `advapi32`.
- **Integration role:** Pulls together core host implementation (`main.c`, `host.c`, `arguments.c`), COM type metadata (`ihost.idl`), and localized resources (`wscript.rc`).
- **Risks/study notes:** Build-time imports indicate COM automation + Win32 UI/console dual behavior; missing/changed import libs would break host object creation or output paths.

### `sources/gaming/wine/programs/wscript/arguments.c`
- **Purpose:** Implements `IArguments2` COM automation object exposed as `WScript.Arguments`.
- **Important symbols:** Global `WCHAR **argums`, `int numOfArgs`; singleton `IArguments2 arguments_obj`; `arguments_ti` used for `IDispatch` forwarding.
- **Dependencies:** OLE automation (`BSTR`, `ITypeInfo_Invoke`, `SysAllocString`), shared globals from `wscript.h`.
- **Integration role:** `main.c` parses/compacts CLI args into `argums`/`numOfArgs`; `host.c` returns this object from `Host_get_Arguments`.
- **Risks:** Fake refcounting (`AddRef`/`Release` constants), no thread-safety, relies on global mutable argument storage lifetime.

### `sources/gaming/wine/programs/wscript/host.c`
- **Purpose:** Implements the main `IHost` automation surface (`WScript`/`WSH` object methods and properties).
- **Important symbols/config:** `wshInteractive`, `wshTimeout`, `BUILDVERSION`, `wshVersionW`, singleton `IHost host_obj`.
- **Key behaviors:** `Echo`, `CreateObject`, `Sleep`, timeout property wiring (`schedule_timeout`), script metadata getters (`ScriptName`, `FullName`, etc.); many methods are stubs (`E_NOTIMPL`).
- **Dependencies:** COM/OLE (`CLSIDFromProgID`, `CoCreateInstance`, `IDispatch`), globals from `main.c` (`scriptFullName`, `arguments_obj`, typeinfo pointers).
- **Integration role:** Object provided to script engine via `IActiveScriptSite::GetItemInfo`; script code calls into this file through dispatch IDs/type info.
- **Risks:** `print_string` allocates `malloc(len)` but writes up to `lena` bytes after conversion (allocation mismatch risk), multiple semi-stubbed WSH APIs, no robust lifetime management for returned interface pointers.

### `sources/gaming/wine/programs/wscript/ihost.idl`
- **Purpose:** IDL contract for automation library exposing `IHost`, `IArguments2`, and `ITextStream`.
- **Important symbols/config:** Library UUID/version `5.6`; interface UUIDs; dual/oleautomation attributes; DISPIDs imported from `ihost_dispid.h`.
- **Dependencies:** `oaidl.idl`, `stdole2.tlb`, generated `ihost.h` used by C sources.
- **Integration role:** Defines the dispatch/type system that `main.c` loads at runtime (`LoadTypeLib`) and that `host.c`/`arguments.c` implement.
- **Risks/study notes:** Interface surface is broader than implementation (notably `ITextStream` and several `IHost` methods), so compatibility is partial.

### `sources/gaming/wine/programs/wscript/ihost_dispid.h`
- **Purpose:** Central DISPID mapping for all automation methods/properties.
- **Important symbols:** `IHOST_*`, `IARGUMENTS2_*`, `ITEXTSTREAM_*` numeric IDs.
- **Dependencies:** Included by IDL and therefore coupled to generated type info and `IDispatch` invocation.
- **Integration role:** Keeps script-visible dispatch identifiers stable across host and typelib.
- **Risks/study notes:** Any numeric change is ABI-breaking for late-bound callers.

### `sources/gaming/wine/programs/wscript/main.c`
- **Purpose:** Program entrypoint and script-engine host orchestration for `wscript.exe`.
- **Important symbols/config:** `wWinMain`, global `scriptFullName`, `host_ti`, `arguments_ti`, `nologo`; ActiveScript site vtables; timeout thread/event machinery.
- **Key behaviors:** Parses host options (`//B`, `//I`, `//T:n`, etc.), resolves script engine from registry (`.ext -> ScriptEngine -> ProgID`), loads script text, initializes ActiveScript, injects named items `WScript`/`WSH`, runs script, formats errors/resources.
- **Dependencies:** Active Scripting COM APIs (`IActiveScript*`), registry APIs, shell arg parsing, resource strings, host/arguments objects.
- **Integration role:** Glue layer connecting CLI, engine selection, COM site callbacks, and the automation object implementations.
- **Risks:** Uses `CP_ACP` for script decoding (no explicit Unicode/BOM handling), several early-return paths with limited cleanup, likely `arguments_ti` release asymmetry, behavior depends on host registry associations.

### `sources/gaming/wine/programs/wscript/resource.h`
- **Purpose:** Resource ID definitions for user-facing messages.
- **Important symbols:** `IDS_USAGE`, `IDS_NO_SCRIPT_FILE`, `IDS_FILE_NOT_FOUND`, `IDS_SCRIPT_LOAD_ERROR`, `IDS_TIMEOUT_EXCEEDED`.
- **Dependencies:** Consumed by `wscript.rc` and `main.c` (`print_resource`).
- **Integration role:** Stable numeric contract between code and string table.
- **Risks/study notes:** ID reuse/reordering must stay synchronized with `.rc`.

### `sources/gaming/wine/programs/wscript/wscript.h`
- **Purpose:** Shared internal header for cross-file globals and API declarations.
- **Important symbols:** externs for `host_obj`, `arguments_obj`, `host_ti`, `arguments_ti`, `scriptFullName`, `argums`, `numOfArgs`, `wshInteractive`, `wshTimeout`; `schedule_timeout`.
- **Dependencies:** Generated `ihost.h`.
- **Integration role:** Couples `main.c`, `host.c`, `arguments.c` around singletons and host state.
- **Risks/study notes:** Heavy global-state design simplifies embedding but increases coupling and reentrancy/thread-safety risk.

### `sources/gaming/wine/programs/wscript/wscript.rc`
- **Purpose:** English string-table resources for usage/help and runtime errors.
- **Important content:** CLI usage text for script host options and error message templates with `%1/%2` inserts.
- **Dependencies:** `resource.h`, Win32 resource system, loaded by `main.c` via `LoadStringW`.
- **Integration role:** Provides all user-facing diagnostics/banner-adjacent text without hardcoding in C.
- **Risks/study notes:** Usage text references `CScript` semantics while module is `wscript.exe`; this may be intentional compatibility text but is worth verifying for UX correctness.

