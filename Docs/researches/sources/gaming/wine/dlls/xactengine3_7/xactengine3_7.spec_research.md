# Research: sources/gaming/wine/dlls/xactengine3_7/xactengine3_7.spec

Source group: `group-019874-130fca4b55cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/xactengine3_7/Makefile.in`
- **Purpose:** Build recipe for Wine’s `xactengine3_7.dll` COM module.
- **Key configuration:**
  - `MODULE = xactengine3_7.dll`
  - `EXTRADEFS = -DXACT3_VER=0x0307` pins this build to XACT 3.7 behavior.
  - `SOURCES` includes `xact_classes.idl` and `xact_dll.c`.
- **Dependencies:**
  - Imports `ole32`, `uuid`, plus `$(FAUDIO_PE_LIBS)`.
  - Includes FAudio compile flags via `$(FAUDIO_PE_CFLAGS)`.
- **Integration role:** Connects Wine COM/XACT frontend to FAudio-backed implementation with a version-specific compile path.
- **Risks:** Changing `XACT3_VER` alters ABI/class UUID selection and many `#if` code paths in `xact_dll.c`.
- **Study notes:** Treat this file as the version gate for all conditional logic in this module.

## `sources/gaming/wine/dlls/xactengine3_7/xact_classes.idl`
- **Purpose:** Declares COM coclass metadata for `XACTEngine`.
- **Important symbols/configuration:**
  - `coclass XACTEngine {}`
  - Version-dependent `uuid(...)` selected by `XACT3_VER`.
  - `threading(both)` for COM threading model.
- **Dependencies:** Consumed by Wine IDL/build tooling (`#pragma makedep register`) to register COM class data.
- **Integration role:** Ensures CLSID matches expected XACT runtime version (here effectively `0x0307`, fallback UUID branch).
- **Risks:** Wrong UUID mapping breaks `DllGetClassObject` consumers expecting specific version CLSID identity.
- **Study notes:** UUID table documents cross-version CLSID compatibility constraints in one place.

## `sources/gaming/wine/dlls/xactengine3_7/xact_dll.c`
- **Purpose:** Main COM server and adapter layer implementing `IXACT3Engine`/Cue/SoundBank/Wave/WaveBank on top of FAudio `FACT*`.
- **Important symbols/configuration:**
  - Core wrapper structs: `XACT3EngineImpl`, `XACT3CueImpl`, `XACT3SoundBankImpl`, `XACT3WaveImpl`, `XACT3WaveBankImpl`.
  - Interface vtables: `XACT3Engine_Vtbl`, `XACT3Cue_Vtbl`, etc.
  - Pointer mapping cache: `wrapper_lookup` (red-black tree + critical section) to translate FACT pointers back to XACT COM wrappers.
  - Notification translation: `xact_notification_type_from_fact`, `fact_notification_type_from_xact`, `unwrap_notificationdesc`, `fact_notification_cb`.
  - COM entry points: `DllMain`, `DllGetClassObject`, class factory methods.
- **Dependencies:**
  - External APIs: FAudio/FACT (`FACT.h`, `FACTCreateEngineWithCustomAllocatorEXT`, `FACTAudioEngine_*`, etc.).
  - Wine internals: `wine/debug.h`, `wine/rbtree.h`.
  - COM/Win32: `objbase.h`, `ole32` patterns, heap and critical section primitives.
  - Version headers via `#if XACT3_VER` (`xact3.h`/`xact.h`, `xaudio2.h`, etc.).
- **Integration role:**
  - Acts as compatibility shim: exposes Microsoft XACT COM interfaces while delegating audio work to FACT.
  - Handles object lifecycle bridging (create/destroy wrappers around FACT objects).
  - Normalizes file I/O callbacks and notification payloads between API shapes.
- **Risks / gaps:**
  - Several stubs (`E_NOTIMPL` / FIXME): channel map/volume legacy funcs, `SetOutputVoices`, `SetOutputVoiceMatrix`, `PrepareInMemoryWave`, `PrepareStreamingWave`.
  - Notification handling only supports listed types; unknown types log FIXME and drop.
  - `CreateStreamingWaveBank` allocates `wrap_readfile_struct` with `CoTaskMemAlloc`; ownership/free path is not obvious in this file.
  - `wrapper_add_entry` warns on duplicates but still returns `S_OK`, which may hide logic issues.
  - `XACT3CF_CreateInstance` does not check return status of `FACTCreateEngineWithCustomAllocatorEXT` before use.
- **Study notes:**
  - Most methods are thin passthroughs with type casts; high-value reading areas are wrapper lookup, notification conversion, and version-conditional sections.
  - `XACT3_VER` drives API surface and behavior heavily; read with preprocessor branches resolved for `0x0307`.

## `sources/gaming/wine/dlls/xactengine3_7/xactengine3_7.spec`
- **Purpose:** Wine export definition for DLL entry points.
- **Important symbols/configuration:**
  - Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/spec mechanism; COM runtime conventions.
- **Integration role:** Publishes COM server hooks so applications can request class objects and registration-related entry points.
- **Risks:** Exports are marked `-private`; external dependency on non-private linkage would fail. Also, implementation coverage of all declared exports must exist elsewhere in build.
- **Study notes:** Minimal surface here; behavior lives in C implementation and shared COM helper code paths in Wine.

