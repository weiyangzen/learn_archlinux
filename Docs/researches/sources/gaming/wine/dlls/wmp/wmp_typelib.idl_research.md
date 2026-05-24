# Research: sources/gaming/wine/dlls/wmp/wmp_typelib.idl

Source group: `group-019822-7531fa5ce100`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wmp/Makefile.in`
- **Purpose:** Build recipe for Wine’s `wmp.dll` ActiveX/COM component.
- **Important symbols/configuration:** `MODULE = wmp.dll`; `IMPORTS = oleaut32 ole32 urlmon shlwapi user32 gdi32`; version metadata set to `12.0.7601.16982`; source list wires core COM/OLE/player/type library files.
- **Dependencies:** OLE/COM, URL parsing, shell path helpers, windowing and GDI.
- **Integration role:** Defines link-time surface and metadata that matches runtime `get_versionInfo()` and registration identity.
- **Risks:** Version strings are hardcoded in multiple places (build metadata and player API), so drift is possible.
- **Study notes:** Use this file as module boundary map; every listed source maps to one major subsystem (factory, OLE host, events, playback, registration/typelib).

### `sources/gaming/wine/dlls/wmp/events.c`
- **Purpose:** Implements COM event plumbing via `IConnectionPointContainer`, `IConnectionPoint`, and `IEnumConnections` for `_WMPOCXEvents`.
- **Important symbols/configuration:** `ConnectionPointContainer_FindConnectionPoint()` only supports `IID__WMPOCXEvents`; `ConnectionPoint_Advise/Unadvise()` manage sink slots; `call_sink()` broadcasts DISPIDs.
- **Dependencies:** `wmp_private.h` object layout; OLE control connection-point interfaces; Wine debug logging.
- **Integration role:** Event bridge used by player logic (`update_state()` in `player.c`) to notify host containers about play/open state transitions.
- **Risks:** `EnumConnections_Next()` appears to increment `cnt` before `IUnknown_AddRef(pgcd[cnt].pUnk)`, which can index the wrong element; `dwCookie` in enumeration is `cnt+1` instead of original sink index; several methods are `E_NOTIMPL`; allocation results in `Advise()` are not checked before use.
- **Study notes:** Focus on sink lifecycle and cookie semantics first; this file is key for host compatibility in scripted/embedded WMP usage.

### `sources/gaming/wine/dlls/wmp/oleobj.c`
- **Purpose:** Implements the OLE/ActiveX object shell (class instance behavior, in-place activation, control interfaces, persistence/class-info stubs).
- **Important symbols/configuration:** `OleObject_QueryInterface()` is the central interface router; `activate_inplace()` creates the child window (`ATL:WMP` class); `WMPFactory_CreateInstance()` initializes player + connection points + extent.
- **Dependencies:** OLE site/frame interfaces, Win32 windowing, typeinfo lookup (`get_typeinfo`), player/event subsystems.
- **Integration role:** Entry point for host containers embedding WMP OCX; ties COM identity to player core and UI window lifecycle.
- **Risks:** In `activate_inplace()`, `ipsite_windowless` is released then reused via cast to `IOleInPlaceSiteEx*` (lifetime bug risk); many COM methods are stubs (`E_NOTIMPL`); `GetClientSite()` returns pointer without `AddRef` (contract mismatch risk).
- **Study notes:** Treat this as host-interop layer; verify reference-count and activation sequencing before expanding functionality.

### `sources/gaming/wine/dlls/wmp/player.c`
- **Purpose:** Implements WMP automation/runtime behavior (`IWMPPlayer4`, `IWMPPlayer`, `IWMPControls`, `IWMPSettings`, `IWMPNetwork`, `IWMPMedia`, `IWMPPlaylist`) and DirectShow playback.
- **Important symbols/configuration:** `update_state()` emits `_WMPOCXEvents`; `WMPControls_play()` builds/runs `IGraphBuilder` and wires `IMediaEventEx` to message window; `player_wnd_proc()` handles `EC_COMPLETE`; defaults set in `init_player()` (`auto_start=TRUE`, `volume=100`).
- **Dependencies:** DirectShow (`IGraphBuilder`, `IMediaControl`, `IMediaSeeking`, `IMediaEvent`, `IBasicAudio`), URI/path APIs (`CreateUri`, `PathRemoveExtensionW`, `PathStripPathW`), event connection points.
- **Integration role:** Functional core behind COM/OLE shell; provides actual media URL handling, play/stop, volume mapping, metadata objects, and state/event transitions.
- **Risks:** Large API surface still `E_NOTIMPL`; `put_currentMedia()` accepts external `IWMPMedia` then stores `unsafe_impl_from_IWMPMedia()` result (NULL possibility/leak/behavior mismatch); network progress methods return fixed `100`; event ordering/state transitions are partial vs native.
- **Study notes:** High-value paths are `put_URL -> put_currentMedia -> controls.play` and `stop/destroy`; review COM ownership around media/playlist wrappers carefully.

### `sources/gaming/wine/dlls/wmp/rsrc.rc`
- **Purpose:** Resource script that includes registry script as Wine registry resource.
- **Important symbols/configuration:** `2 WINE_REGISTRY wmp.rgs`.
- **Dependencies:** `wmp.rgs` content and Wine resource tooling.
- **Integration role:** Enables `DllRegisterServer`-style registration data packaging for CLSID/ProgID setup.
- **Risks:** Minimal logic; risk is only mismatch between registry script and runtime COM behavior.
- **Study notes:** Pair with `wmp.rgs` and `OleObject_GetMiscStatus()` for consistency checks.

### `sources/gaming/wine/dlls/wmp/wmp.rgs`
- **Purpose:** COM registration template for Windows Media Player control class/progid and related keys.
- **Important symbols/configuration:** CLSID `{6BF52A52-394A-11D3-B153-00C04F79FAA6}`; ProgID `'WMPlayer.OCX.7'`; `MiscStatus` value `131473`; HKLM multimedia `WMPlayer\Extensions` scaffolding.
- **Dependencies:** Registry registration pipeline and class factory (`DllGetClassObject`).
- **Integration role:** Makes the OCX discoverable/creatable by COM hosts.
- **Risks:** Registration claims broader capability than implementation (many stubs); `MiscStatus` must stay aligned with `OleObject_GetMiscStatus()` flags.
- **Study notes:** Use as canonical external identity map (CLSID/ProgID), especially for host compatibility debugging.

### `sources/gaming/wine/dlls/wmp/wmp.spec`
- **Purpose:** Export definition for the DLL.
- **Important symbols/configuration:** Private stdcall exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`; plus numbered stubs `3000/3002/3003/3004`.
- **Dependencies:** Implementations provided across module/RPC proxy infrastructure.
- **Integration role:** Defines ABI-visible entrypoints expected by COM/runtime loader.
- **Risks:** Numbered stubs are placeholders; missing/partial implementations can break consumers relying on those ordinals.
- **Study notes:** Cross-check with actual compiled exports when troubleshooting registration/load failures.

### `sources/gaming/wine/dlls/wmp/wmp_main.c`
- **Purpose:** DLL lifecycle and class factory root; typelib loading/caching.
- **Important symbols/configuration:** `DllMain`, `DllGetClassObject`, singleton `WMPFactory`; `get_typeinfo()` lazy-loads `LIBID_WMPLib` and caches `ITypeInfo*`.
- **Dependencies:** COM class factory mechanics, registry type library availability, teardown hooks (`unregister_wmp_class`, `unregister_player_msg_class`).
- **Integration role:** Global bootstrap for object creation and type information used by `IProvideClassInfo2`.
- **Risks:** Typelib load depends on registration state (`LoadRegTypeLib`); if missing, class-info paths fail even when object creation works.
- **Study notes:** This file explains startup/shutdown ordering and shared global state ownership.

### `sources/gaming/wine/dlls/wmp/wmp_private.h`
- **Purpose:** Internal contract: object layouts, subsystem APIs, helper utilities.
- **Important symbols/configuration:** `WindowsMediaPlayer` aggregates all implemented COM interfaces and DirectShow state; `ConnectionPoint`, `WMPMedia`, `WMPPlaylist` structs; `typeinfo_id` and `return_bstr()`.
- **Dependencies:** `windows.h`, `ole2.h`, `dshow.h`, generated `wmp.h`.
- **Integration role:** Single source of truth for cross-file object identity and lifecycle coupling.
- **Risks:** `unsafe_impl_from_IWMPMedia/Playlist` pattern depends on vtbl identity, limiting interoperability with foreign implementations.
- **Study notes:** Read this first when tracing any method because most `impl_from_*` casts depend directly on these layouts.

### `sources/gaming/wine/dlls/wmp/wmp_typelib.idl`
- **Purpose:** Typelib build hook wrapper for WMP interfaces.
- **Important symbols/configuration:** `#pragma makedep regtypelib`; includes `wmp.idl`.
- **Dependencies:** IDL definitions in `wmp.idl` and registration typelib generation pipeline.
- **Integration role:** Produces/links type library consumed by `LoadRegTypeLib` in runtime class-info support.
- **Risks:** If typelib registration/build is missing, `IProvideClassInfo2_GetClassInfo` path degrades.
- **Study notes:** This file is intentionally thin; real interface schema lives in included `wmp.idl`.

