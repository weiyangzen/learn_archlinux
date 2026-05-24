# Research: sources/gaming/wine/dlls/hlink/hlink_classes.idl

Source group: `group-018877-680160116c72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/hlink/Makefile.in`
- **Purpose**: Build definition for `hlink.dll` in Wine.
- **Important config**:
  - `MODULE = hlink.dll`, `IMPORTLIB = hlink`.
  - Eager imports: `uuid`, `shell32`, `ole32`, `advapi32`.
  - Delay import: `urlmon` (used for URL moniker/binding paths).
  - Sources wired: `browse_ctx.c`, `extserv.c`, `hlink_classes.idl`, `hlink_main.c`, `link.c`.
- **Dependencies**: COM/OLE stack plus shell and registry APIs via linked DLLs.
- **Integration role**: Top-level wiring that determines which implementation units and COM registration metadata get compiled into the DLL.
- **Risks / study notes**: Delay-loaded `urlmon` means URL-binding paths may fail later at runtime rather than load time; confirm fallback/error handling in `link.c`/`hlink_main.c`.

---

## `sources/gaming/wine/dlls/hlink/browse_ctx.c`
- **Purpose**: Implements `IHlinkBrowseContext` (navigation stack and ROT interaction for hyperlink browsing context).
- **Important symbols**:
  - `HlinkBCImpl` with `links` list, `current` pointer, optional `HLBWINFO`.
  - `link_entry` stores `IHlink*` items.
  - `HLinkBrowseContext_Constructor` creates COM object.
  - `context_get_entry()` resolves `HLID_*` selectors (`CURRENT/NEXT/PREVIOUS/TOP/BOTTOM`).
- **Key behavior**:
  - `SetInitialHlink` initializes first stack entry once.
  - `UpdateHlink`, `GetHlink`, `SetCurrentHlink` manage stack entries.
  - `Register`/`GetObject`/`Revoke` use ROT with composite moniker rooted at `WINEHLINK`.
- **Dependencies**: `IMoniker`, `IRunningObjectTable`, `IHlink` creation via `HlinkCreateFromMoniker`, Wine list utilities.
- **Integration role**: Shared browse-state service consumed by navigation paths (`HlinkOnNavigate`, `IHlink::Navigate` flow).
- **Risks**:
  - Several methods are stubbed (`EnumNavigationStack`, `QueryHlink`, `Clone`, `Close`, partial `OnNavigateHlink`), reducing API completeness.
  - `SetInitialHlink` does not check `HlinkCreateFromMoniker` result before storing.
  - No explicit synchronization for list/current pointer beyond refcount atomics.

---

## `sources/gaming/wine/dlls/hlink/extserv.c`
- **Purpose**: Implements extension services object exposing `IAuthenticate`, `IHttpNegotiate`, and `IExtensionServices`.
- **Important symbols**:
  - `ExtensionService` dual-role object with inner unknown + delegating outer unknown (`outer_unk`) to support aggregation rules.
  - `HlinkCreateExtensionServices()` exported factory.
  - `ExtServ_ImplSetAdditionalHeaders`, `ExtServ_ImplSetAuthenticateData` internal state mutators.
- **Key behavior**:
  - `IAuthenticate::Authenticate` returns stored hwnd/user/pass via `CoTaskMem`-allocated copies.
  - `IHttpNegotiate::BeginningTransaction` injects configured headers; `OnResponse` currently no-op except output null.
  - Header setter ensures CRLF termination.
- **Dependencies**: COM aggregation patterns, `hlink_co_strdupW`, Win32 string APIs.
- **Integration role**: Supplies HTTP auth/header customization object for hyperlink/network consumers.
- **Risks**:
  - `wcsdup` on possibly NULL `pwzUsername`/`pwzPassword` is unchecked.
  - No validation for malformed header content beyond newline suffix normalization.
  - `OnResponse` ignores response code/headers entirely.

---

## `sources/gaming/wine/dlls/hlink/hlink.spec`
- **Purpose**: Export table/ordinals for `hlink.dll`.
- **Important config**:
  - Core exports: creation (`HlinkCreateFrom*`), navigation (`HlinkNavigate*`, `HlinkOnNavigate`), parse/resolve helpers, extension services.
  - COM entry points exported as private: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
  - Multiple exports marked `stub` (not implemented).
- **Dependencies**: ABI contract with callers expecting Windows `hlink.dll` ordinals/signatures.
- **Integration role**: Defines external callable surface and compatibility footprint.
- **Risks / study notes**:
  - Stubbed ordinals are compatibility gaps.
  - Signature drift here would break consumers even if C implementations exist.

---

## `sources/gaming/wine/dlls/hlink/hlink_classes.idl`
- **Purpose**: COM class registration metadata and interface exposure.
- **Important symbols/config**:
  - `StdHlink` (`CLSID 79eac9d0-...`) exposes `IHlink`, `IPersistStream`, `IDataObject`.
  - `StdHlinkBrowseContext` (`CLSID 79eac9d1-...`) exposes `IHlinkBrowseContext`.
  - `threading(apartment)` for both coclasses.
  - `#pragma makedep register` indicates registration artifact generation.
- **Dependencies**: Consumed by build/registration tooling; matched by `DllGetClassObject` in `hlink_main.c`.
- **Integration role**: Formal COM identity layer tying CLSIDs to runtime class factory behavior.
- **Risks**: Any mismatch between IDL contracts and factory/interface implementation causes COM activation/query failures.

---

## `sources/gaming/wine/dlls/hlink/hlink_main.c`
- **Purpose**: Main exported API implementations and class-factory plumbing.
- **Important symbols**:
  - Factories: `CFImpl`, static factories for `HLink_Constructor` and `HLinkBrowseContext_Constructor`.
  - Exports: `HlinkCreateFromMoniker`, `HlinkCreateFromString`, `HlinkCreateBrowseContext`, `HlinkNavigate`, `HlinkOnNavigate`, `HlinkClone`, etc.
  - `DllGetClassObject` maps CLSIDs to class factories.
- **Key behavior**:
  - Create helpers instantiate `CLSID_StdHlink`, then configure moniker/string/location/friendly name/site.
  - Navigation helper dispatches to frame or link object depending on parameters.
  - `HlinkGetSpecialReference` reads IE registry values (`Start Page`, `Search Page`).
  - `HlinkParseDisplayName` handles `file:` specially then moniker parsing fallbacks.
  - `HlinkResolveMonikerForData` binds moniker to storage with optional status callback.
- **Dependencies**: OLE/COM, moniker APIs, WinReg (`advapi32`), shell/OLE binding interfaces.
- **Integration role**: Public façade and activation entrypoint for the whole DLL.
- **Risks**:
  - Several exports still `E_NOTIMPL`.
  - `HlinkCreateFromString` has early `E_OUTOFMEMORY` returns after object creation without obvious release path (potential leak path).
  - Relies on legacy IE registry keys; behavior depends on key presence.

---

## `sources/gaming/wine/dlls/hlink/hlink_private.h`
- **Purpose**: Internal shared header for hlink module.
- **Important symbols**:
  - Declares constructors: `HLink_Constructor`, `HLinkBrowseContext_Constructor`.
  - Enables `COBJMACROS`.
  - Utility `hlink_co_strdupW` allocating with `CoTaskMemAlloc`.
- **Dependencies**: Core Win32/OLE headers plus `hlink.h`.
- **Integration role**: Common ABI/types/utilities used across implementation files.
- **Risks / study notes**:
  - `hlink_co_strdupW` does not guard `CoTaskMemAlloc` failure before `memcpy`.
  - Memory ownership convention is mixed in codebase (`malloc/free`, `CoTaskMemAlloc/Free`, `wcsdup/free`), so call-site discipline matters.

---

## `sources/gaming/wine/dlls/hlink/link.c`
- **Purpose**: Core `IHlink` object implementation, plus `IPersistStream`, `IDataObject`, and async bind callback glue.
- **Important symbols**:
  - `HlinkImpl` stores hyperlink state (moniker/location/friendly/frame/site) and async navigation state.
  - `__GetMoniker` resolves relative vs absolute references, composing site moniker when needed.
  - `IHlink_fnNavigate` handles direct target navigation or shell fallback.
  - Serialization constants: `HLINK_SAVE_MAGIC`, bit flags, save/load helpers.
- **Key behavior**:
  - Supports moniker/string set/get, friendly name, target frame, site association.
  - Navigation path:
    - With browse context: try context object lookup, else bind moniker (sync or async) and drive `IHlinkTarget::Navigate`.
    - Without browse context: shell execute target string.
  - Async binding uses embedded `IBindStatusCallback` that forwards to user callback and finalizes retained async resources on stop.
  - Persistence saves/loads moniker, location, friendly name, frame name.
- **Dependencies**: OLE monikers/streams/bind APIs, shell execute, `IHlinkSite`, `IHlinkTarget`, `urlmon`-related bind status callbacks.
- **Integration role**: Main behavior engine backing `CLSID_StdHlink`; consumed by APIs in `hlink_main.c`.
- **Risks**:
  - Large surface of stubs (`IDataObject` methods, `GetMiscStatus`, bind callback partial methods) limits interoperability.
  - Potential null-deref risks where `wcsdup` results are not checked.
  - Complex async state (`async_bind_ctx`, `bind_callback`, `async_browse_ctx`) is cleanup-sensitive; leaks/dangling refs possible if uncommon callback sequences occur.
  - Serialization includes partially understood flag `0x4` (`FIXME`), so exact wire compatibility may be incomplete.

