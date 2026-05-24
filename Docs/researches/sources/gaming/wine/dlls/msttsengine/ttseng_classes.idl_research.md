# Research: sources/gaming/wine/dlls/msttsengine/ttseng_classes.idl

Source group: `group-019129-eda86e455a0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msttsengine/Makefile.in`
- **Purpose:** Build definition for Wine’s `msttsengine.dll` module.
- **Important symbols/config:**  
- `MODULE = msttsengine.dll` sets produced DLL name.  
- `IMPORTS = ole32` declares COM/runtime dependency.  
- `SOURCES` includes `main.c`, `tts.c`, `ttseng_classes.idl`.
- **Dependencies:** Wine build system, `ole32`, generated artifacts from `ttseng_classes.idl`.
- **Integration role:** Wires COM class registration metadata + implementation files into one DLL.
- **Risks:** Minimal here; incorrect source/import lists would break COM class availability at runtime.
- **Study notes:** Track how `idl` output provides `CLSID_TTSEngineCom` used in `DllGetClassObject`.

### `sources/gaming/wine/dlls/msttsengine/main.c`
- **Purpose:** DLL entry and COM class factory routing for `TTSEngineCom`.
- **Important symbols/config:**  
- `DllMain` disables thread attach/detach callbacks on process attach.  
- `struct class_factory` stores `IClassFactory` vtable + `create_instance` callback.  
- `ttsengine_cf` binds class factory to `ttsengine_create`.  
- `DllGetClassObject` returns class factory only for `CLSID_TTSEngineCom`.
- **Dependencies:** COM APIs (`IClassFactory`, GUID comparison), generated class ID header (`ttseng_classes.h`), local constructor (`ttsengine_create`).
- **Integration role:** Entry point for COM activation; bridges CLSID lookup to object construction in `tts.c`.
- **Risks:**  
- Factory refcount is non-owning (`AddRef` returns `2`, `Release` returns `1`), acceptable for static singleton pattern but easy to misread.  
- `LockServer` is stubbed (`FIXME`) and does not affect unload behavior.
- **Study notes:** This file is activation plumbing only; object behavior lives in `tts.c`.

### `sources/gaming/wine/dlls/msttsengine/msttsengine.spec`
- **Purpose:** Export table for DLL entry points in Wine spec format.
- **Important symbols/config:** Exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` as `-private`.
- **Dependencies:** Requires corresponding implementations somewhere in module/Wine infrastructure.
- **Integration role:** Makes COM-required functions callable via DLL exports.
- **Risks:** If any exported symbol is missing or mismatched signature, registration/activation fails.
- **Study notes:** In provided sources only `DllGetClassObject` is visible; verify where others are implemented/generated.

### `sources/gaming/wine/dlls/msttsengine/tts.c`
- **Purpose:** Core COM object implementing `ISpTTSEngine` and `ISpObjectWithToken`.
- **Important symbols/config:**  
- `struct ttsengine` holds dual interfaces, `LONG ref`, and optional `ISpObjectToken *token`.  
- `ttsengine_QueryInterface` supports `IUnknown`, `ISpTTSEngine`, `ISpObjectWithToken`.  
- `ttsengine_Speak` and `ttsengine_GetOutputFormat` are stubs returning `E_NOTIMPL`.  
- `objwithtoken_SetObjectToken` is semi-stub: accepts one-time token set, returns `SPERR_ALREADY_INITIALIZED` if repeated.  
- `ttsengine_create` allocates object, initializes vtables, returns requested interface.
- **Dependencies:** SAPI headers (`sapiddk.h`, `sperror.h`), COM lifetime rules, `ISpObjectToken`.
- **Integration role:** Actual instantiated engine object returned by class factory in `main.c`.
- **Risks:**  
- TTS functionality is not implemented (`Speak`, `GetOutputFormat`), so synthesis clients will fail at runtime.  
- Token handling is minimal; no validation of token properties/capabilities.  
- Behavior likely sufficient for “object exists” expectations but not for real speech output.
- **Study notes:** Useful baseline for interface/lifetime behavior; missing engine pipeline is the main extension area.

### `sources/gaming/wine/dlls/msttsengine/ttseng_classes.idl`
- **Purpose:** COM coclass definition and registration metadata for `TTSEngineCom`.
- **Important symbols/config:**  
- `uuid(c64501f6-e6e6-451f-a150-25d0839bc510)` identifies `CLSID_TTSEngineCom`.  
- `threading(both)` declares threading model.  
- Coclass exposes `ISpTTSEngine` and `ISpObjectWithToken`.  
- `#pragma makedep register` indicates registration-related build dependency behavior.
- **Dependencies:** MIDL/Wine IDL generation and COM registration pipeline.
- **Integration role:** Defines CLSID and interface map consumed by class factory and registration.
- **Risks:** UUID/threading/interface mismatches would break client activation or marshaling assumptions.
- **Study notes:** CLSID here must stay aligned with `DllGetClassObject` checks.

### `sources/gaming/wine/dlls/msttsengine/ttseng_private.h`
- **Purpose:** Internal header for cross-file declarations in this DLL.
- **Important symbols/config:** Declares `HRESULT ttsengine_create(REFIID iid, void **obj);`.
- **Dependencies:** Basic Windows/Wine types (`windef.h`, `winternl.h`) and standard integer/bool headers.
- **Integration role:** Connects `main.c` class factory to `tts.c` object construction.
- **Risks:** Small surface; primary risk is signature drift between declaration and implementation.
- **Study notes:** Keep this header minimal/internal; it currently serves one constructor declaration only.

