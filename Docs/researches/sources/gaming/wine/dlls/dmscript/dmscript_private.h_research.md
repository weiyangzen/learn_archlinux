# Research: sources/gaming/wine/dlls/dmscript/dmscript_private.h

Source group: `group-018761-5e3fad12542f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/dmscript/Makefile.in`
- **Purpose:** Build definition for Wine’s `dmscript.dll` (DirectMusic Scripting module).
- **Important symbols/configuration:** `MODULE=dmscript.dll`, `PARENTSRC=../dmusic`, version metadata (`5,3,0,900`), source list (`dmobject.c`, `dmscript.idl`, `dmscript_main.c`, `script.c`, `scripttrack.c`, `rsrc.rc`).
- **Dependencies:** Links/imports `dxguid`, `uuid`, `ole32`, `advapi32`.
- **Integration role:** Declares compilation and linkage surface for COM classes and resource/registration support.
- **Risks:** If imports or source list drift from implementation, COM registration/loading can fail at runtime.
- **Study notes:** `PARENTSRC=../dmusic` implies shared helpers/types are expected from sibling DirectMusic code.

### FILE: `sources/gaming/wine/dlls/dmscript/dmscript.idl`
- **Purpose:** Declares COM coclasses exposed by `dmscript.dll` and associates CLSIDs/ProgIDs/threading model.
- **Important symbols/configuration:** Coclasses include `DirectMusicScript`, `DirectMusicScriptTrack`, several `AutoImp*` types, `AudioVBScript`; all `threading(both)`.
- **Dependencies:** Interface names come from DirectMusic headers/type libraries (`IDirectMusicScript`, `IDirectMusicScriptTrack`, etc.).
- **Integration role:** Provides canonical COM identity metadata used by class factory/registration.
- **Risks:** Many declared classes are not implemented in code (factory often returns class-not-available), so clients may instantiate CLSIDs that exist in IDL but fail at runtime.
- **Study notes:** Contains preserved typo in ProgID (`DirectMusicScripSourceCodeLoader`) marked `/* sic */`; likely intentional compatibility detail.

### FILE: `sources/gaming/wine/dlls/dmscript/dmscript.rgs`
- **Purpose:** Registry script resource for COM/ProgID registration.
- **Important symbols/configuration:** Registers `AudioVBScript` and `AudioVBScript.1` keys under `HKCR`.
- **Dependencies:** Consumed via `WINE_REGISTRY` resource entry.
- **Integration role:** Supports `DllRegisterServer`/`DllUnregisterServer` registration behavior.
- **Risks:** Very narrow registration footprint compared with IDL’s many coclasses; possible intentional minimalism or incomplete registration coverage.
- **Study notes:** Focused only on ProgID aliases, not full CLSID trees in this file snippet.

### FILE: `sources/gaming/wine/dlls/dmscript/dmscript.spec`
- **Purpose:** Export map for DLL entry points.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** COM loader and Wine module infrastructure.
- **Integration role:** Enables COM activation and server registration lifecycle.
- **Risks:** Export/interface mismatch would break COM activation; marked `-private`, so intended for internal/COM use rather than public API.
- **Study notes:** `DllGetClassObject` is the key functional path shown in `dmscript_main.c`.

### FILE: `sources/gaming/wine/dlls/dmscript/dmscript_main.c`
- **Purpose:** Implements class-factory plumbing and CLSID dispatch for the DLL.
- **Important symbols/configuration:**  
  - `IClassFactoryImpl` (vtbl + create callback)  
  - `create_unimpl_instance()` returns `CLASS_E_CLASSNOTAVAILABLE`  
  - Static factories for each CLSID, only `ScriptTrack` and `Script` mapped to real creators.
- **Dependencies:** COM core headers, DirectMusic GUIDs (`dmusici.h`), local creators from `dmscript_private.h`.
- **Integration role:** `DllGetClassObject` maps requested CLSID to class factory and gates instantiation capability.
- **Risks:**  
  - `DllGetClassObject` accepts only `IID_IClassFactory` (strict path).  
  - Most classes are placeholders; callers can discover CLSIDs but fail at instantiation.  
  - Non-heap factory objects use fixed AddRef/Release values (intentional but nonstandard-looking).
- **Study notes:** Implementation is explicitly staged: activation surface exists first, functional class coverage is partial.

### FILE: `sources/gaming/wine/dlls/dmscript/dmscript_private.h`
- **Purpose:** Internal header for dmscript implementation units.
- **Important symbols/configuration:** Declares class-factory creation functions: `DMUSIC_CreateDirectMusicScriptImpl`, `DMUSIC_CreateDirectMusicScriptTrack`.
- **Dependencies:** Pulls in Win32, Wine debug/list, and DirectMusic interfaces/format headers (`dmusici.h`, `dmusicf.h`, `dmusics.h`).
- **Integration role:** Common include tying together `dmscript_main.c`, `script.c`, `scripttrack.c`.
- **Risks:** Broad include surface can increase coupling; only two creators declared, matching the only implemented classes.
- **Study notes:** Confirms architectural split: generic DLL factory layer + per-class implementation files.

### FILE: `sources/gaming/wine/dlls/dmscript/rsrc.rc`
- **Purpose:** Resource script embedding registration data.
- **Important symbols/configuration:** `1 WINE_REGISTRY dmscript.rgs` with `@makedep` on `dmscript.rgs`.
- **Dependencies:** Wine resource/registration mechanism.
- **Integration role:** Binds `.rgs` data into the DLL so registration exports can apply it.
- **Risks:** If `.rgs` is incomplete, registration succeeds but runtime COM discovery may still be partial.
- **Study notes:** Lightweight but critical glue for COM registration.

### FILE: `sources/gaming/wine/dlls/dmscript/script.c`
- **Purpose:** Core `IDirectMusicScript` object implementation plus parsing/loading of script RIFF data.
- **Important symbols/configuration:**  
  - `struct script` stores COM iface, `dmobject`, refcount, performance pointer, script header/version, `lang`, `source`.  
  - `IDirectMusicScript` vtbl mostly stubs returning `S_OK` with `FIXME` logs.  
  - `script_IDirectMusicObject_ParseDescriptor` validates `DMUS_FOURCC_SCRIPT_FORM`.  
  - `script_persist_stream_Load` parses chunks: header/version/language/source/container references.
- **Dependencies:** `dmobject` helper APIs and stream chunk utilities (`stream_get_chunk`, `dmobj_parsedescriptor`, etc.), DirectMusic FOURCC/constants.
- **Integration role:** Provides the only implemented script-class instantiation path (`DMUSIC_CreateDirectMusicScriptImpl`) and file parsing behavior for script assets.
- **Risks:**  
  - Many behavioral methods are stubbed yet return success, which may mask missing functionality for callers.  
  - `Init` stores `pPerformance` without visible AddRef/release management in this file (lifetime risk depending on external contract).  
  - External source loading via `REF_LIST` is explicitly unimplemented.
- **Study notes:** Parsing logic is more mature than execution logic; loader/descriptor compatibility seems prioritized over script runtime semantics.

### FILE: `sources/gaming/wine/dlls/dmscript/scripttrack.c`
- **Purpose:** Implements `IDirectMusicTrack8`/`IPersistStream` shell for DirectMusic script track objects.
- **Important symbols/configuration:**  
  - `DirectMusicScriptTrack` struct with dual interfaces, refcount, `DMUS_OBJECTDESC`.  
  - `dmtrack8_vtbl` methods: many stubs (`Init*`, `Play*`, `Clone`) return `S_OK`; parameter methods return DirectMusic “unsupported” codes; compose/join return `E_NOTIMPL`.  
  - `IPersistStream` implementation has `Load` stub and save/size as `E_NOTIMPL`.
- **Dependencies:** DirectMusic track interfaces and constants from included headers.
- **Integration role:** Backing implementation for `CLSID_DirectMusicScriptTrack` class factory in `dmscript_main.c`.
- **Risks:**  
  - Success-returning stubs can produce false-positive behavior in higher layers.  
  - Persistence support is incomplete, so serialized track data likely not functional.  
  - Limited param support may break components expecting full `IDirectMusicTrack8` semantics.
- **Study notes:** Object identity/COM wiring is in place; musical/script playback behavior is largely scaffold-level.

