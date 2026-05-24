# Research: sources/gaming/wine/dlls/mmdevapi/audiosessionmanager.c

Source group: `group-019031-4da20cd9a7d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mmdevapi/Makefile.in`
- **Purpose:** Build recipe for `mmdevapi.dll` in Wine.
- **Important config:** `MODULE = mmdevapi.dll`; imported DLLs include `ole32`, `oleaut32`, `user32`, `advapi32`, `version`; delayed import `winmm`.
- **Dependencies:** Source units split by concern (`devenum`, `client`, `session`, `spatialaudio`, etc.) plus COM class IDL.
- **Integration role:** Defines the compilation/link composition of the whole MMDevice/AUDCLNT implementation surface.
- **Risks:** Delayed `winmm` usage means runtime path depends on successful late binding; missing source registration here would silently drop functionality.
- **Study notes:** Use this file as the component map before diving into per-file behavior.

## `sources/gaming/wine/dlls/mmdevapi/audiosessionmanager.c`
- **Purpose:** Implements `IAudioSessionManager2` and `IAudioSessionEnumerator` for per-device session discovery/control.
- **Important symbols:** `g_sessions_lock`, `sessions_lock()/sessions_unlock()`, `create_session_enumerator()`, `AudioSessionManager_Create()`.
- **Dependencies:** `session.c` APIs (`get_audio_session_wrapper`, `get_audio_sessions`), `IMMDevice`, `audiopolicy` interfaces.
- **Integration role:** Bridges endpoint device activation to session-level COM interfaces used by app volume/session UI logic.
- **Risks:** Notification/ducking APIs are stubs (`E_NOTIMPL`); manager stores raw `IMMDevice *` without local `AddRef/Release`, so lifetime relies on external ownership discipline.
- **Study notes:** Session enumeration is snapshot-based (GUID list copied at creation), not live-updating.

## `sources/gaming/wine/dlls/mmdevapi/audiovolume.c`
- **Purpose:** Minimal `IAudioEndpointVolumeEx` implementation for endpoint-level master volume/mute.
- **Important symbols:** `AEVImpl`, `AEV_SetMasterVolumeLevel`, `AEV_SetMute`, `AEV_GetVolumeRange`, `AudioEndpointVolume_Create`.
- **Dependencies:** COM endpoint volume interfaces; no backend calls here.
- **Integration role:** Returned by `IMMDevice::Activate` for `IAudioEndpointVolume(Ex)`.
- **Risks:** Many methods are stubs/`E_NOTIMPL`; scalar/channel APIs mostly non-functional, so apps expecting full endpoint-volume semantics may degrade.
- **Study notes:** State is in-memory per object instance (not persisted/shared per device).

## `sources/gaming/wine/dlls/mmdevapi/client.c`
- **Purpose:** Core `IAudioClient3` stack plus service interfaces (`IAudioRenderClient`, `IAudioCaptureClient`, clocks, stream volume).
- **Important symbols:** `stream_init()`, `adjust_timing()`, `validate_fmt()`, `client_GetService()`, `set_stream_volumes()`, `AudioClient_Create()`.
- **Dependencies:** Unix backend via `wine_unix_call(...)` (`create_stream`, buffers, timing, start/stop, etc.); session subsystem (`get_audio_session`, wrappers); device-name mapping from `devenum.c`.
- **Integration role:** Main WASAPI compatibility layer translating Windows contracts to Wine Unix audio driver calls.
- **Risks:** Complex mode/flag matrix (shared/exclusive/event/loopback) with many edge-path returns; race sensitivity around stream/session teardown; behavior gaps where backend returns `E_NOTIMPL`.
- **Study notes:** `validate_fmt()` is the key gate for supported PCM/float semantics; loopback capture rewrites target device and dataflow during init.

## `sources/gaming/wine/dlls/mmdevapi/devenum.c`
- **Purpose:** Implements `IMMDeviceEnumerator`, `IMMDevice`, `IMMDeviceCollection`, `IPropertyStore`, partial topology connectors, and default-device notifications.
- **Important symbols:** `MMDevice_Create`, `MMDevEnum_GetDefaultAudioEndpoint`, `MMDevice_Activate`, `MMDevPropStore_*`, notification thread (`notif_thread_proc`), cache helpers (`get_device_name_from_guid`).
- **Dependencies:** Registry (`HKLM ... MMDevices`, `HKCU Software\Wine\Drivers`), Unix driver props (`get_prop_value`, endpoint IDs), activation hooks to `AudioClient_Create`, `AudioEndpointVolume_Create`, `AudioSessionManager_Create`, `SpatialAudioClient_Create`.
- **Integration role:** Device discovery/identity/property backbone for everything else in `mmdevapi`.
- **Risks:** Many topology methods are partial stubs; notification callback list has no duplicate checks; manual registry serialization and cache coherence can drift; one allocation check in collection creation appears error-prone (`if (!This->devices_count)` after malloc).
- **Study notes:** Friendly-name override table includes Sony controller IDs, showing app-compat naming patches in this layer.

## `sources/gaming/wine/dlls/mmdevapi/main.c`
- **Purpose:** DLL entry, driver selection/init, COM class factory export, MIDI message bridge, and `ActivateAudioInterfaceAsync`.
- **Important symbols:** `init_driver()`, `load_driver()`, `DllGetClassObject()`, `DriverProc/midMessage/modMessage/auxMessage`, `ActivateAudioInterfaceAsync`.
- **Dependencies:** Wine Unix lib loader (`__wine_load_unix_lib`), driver unix function table, `MMDevEnum_*`, WinMM callback conventions.
- **Integration role:** Bootstraps selected audio backend and exposes public entrypoints from `mmdevapi.dll`.
- **Risks:** Driver priority probing and fallback list determine runtime behavior heavily; async activation uses raw thread creation and immediate callback, not a richer async scheduler; unsupported activate-path formats map to file-not-found.
- **Study notes:** `InitOnceExecuteOnce` guards global init, so class factory access is the trigger path for backend loading.

## `sources/gaming/wine/dlls/mmdevapi/mmdevapi.spec`
- **Purpose:** Export definition for `mmdevapi.dll`.
- **Important symbols/config:** Only ordinal 17 is implemented publicly (`ActivateAudioInterfaceAsync`); ordinals 2–16 are stubs.
- **Dependencies:** Maps to implementations in `main.c` and private Wine extension entrypoints (`DriverProc`, `midMessage`, etc.).
- **Integration role:** ABI contract layer between loader/callers and compiled code.
- **Risks:** Stubbed ordinals can break consumers expecting legacy/private exports.
- **Study notes:** Wine-specific private exports indicate dual role: Windows API surface plus internal multimedia driver bridge.

## `sources/gaming/wine/dlls/mmdevapi/mmdevapi_classes.idl`
- **Purpose:** COM class registration metadata for `MMDeviceEnumerator`.
- **Important symbols:** Coclass `MMDeviceEnumerator` with CLSID `bcde0395-e52f-467c-8e3d-c4579291692e`, threading model `both`.
- **Dependencies:** `IMMDeviceEnumerator` interface definition from imported headers/IDL.
- **Integration role:** Drives COM registration/proxy generation for class factory exposure.
- **Risks:** Minimal scope (single coclass); any mismatch with class-factory handling would break activation.
- **Study notes:** `#pragma makedep register` ties this file into registration-oriented build steps.

## `sources/gaming/wine/dlls/mmdevapi/mmdevapi_private.h`
- **Purpose:** Internal shared declarations/types for all mmdevapi source units.
- **Important symbols:** `struct audio_client`, `struct audio_session`, `AudioSessionWrapper`, `MMDevice`, `DriverFuncs`, `wine_unix_call()` helper, cross-file function prototypes.
- **Dependencies:** `wine/unixlib.h`, `unixlib.h`, COM audio headers.
- **Integration role:** Contract layer binding device/session/client implementations and backend call conventions.
- **Risks:** `wine_unix_call()` asserts zero `NTSTATUS`, so backend failures at this level can hard-stop in debug/assert builds.
- **Study notes:** Read this first to understand ownership graphs (`audio_client` <-> `audio_session` <-> wrappers).

## `sources/gaming/wine/dlls/mmdevapi/session.c`
- **Purpose:** Shared audio-session model plus implementations for `IAudioSessionControl2`, `ISimpleAudioVolume`, `IChannelAudioVolume`.
- **Important symbols:** global `sessions` list, `session_create()`, `get_audio_session()`, `get_audio_session_wrapper()`, volume/mute mutators that call `set_stream_volumes()`.
- **Dependencies:** `client.c` stream-volume application function, global session lock from `audiosessionmanager.c`, Unix `is_started` query.
- **Integration role:** Centralizes per-session state used by both `IAudioClient::GetService` and session-manager enumeration paths.
- **Risks:** Notification callbacks and event-context semantics are largely stubbed/ignored; session list is process-global with manual lifetime behavior.
- **Study notes:** Session identity is `(IMMDevice*, GUID)`; channel volume arrays auto-grow to max seen channel count.

## `sources/gaming/wine/dlls/mmdevapi/spatialaudio.c`
- **Purpose:** Partial implementation of `ISpatialAudioClient`, `ISpatialAudioObjectRenderStream`, `ISpatialAudioObject`, and `IAudioFormatEnumerator`.
- **Important symbols:** `SAC_ActivateSpatialAudioStream`, `SAORS_Begin/EndUpdatingAudioObjects`, `static_mask_to_channels()`, `activate_stream()`.
- **Dependencies:** Reuses standard `IAudioClient`/`IAudioRenderClient` path for output; relies on event-driven shared-mode stream; object format fixed to mono float 48 kHz.
- **Integration role:** Compatibility shim for apps requesting Windows spatial audio APIs, mapped onto channel mixing.
- **Risks:** Dynamic objects unsupported (`count=0`/errors), many methods `E_NOTIMPL`, static-object-only mixing; format support is intentionally narrow.
- **Study notes:** Stream update protocol enforces strict Begin/End order using `update_frames == ~0` sentinel.

## `sources/gaming/wine/dlls/mmdevapi/unixlib.h`
- **Purpose:** ABI contract between Windows-side mmdevapi code and Unix-side audio/MIDI driver modules.
- **Important symbols/config:** `enum unix_funcs` opcode table; parameter structs for each call (`create_stream_params`, `get_mix_format_params`, MIDI params, etc.); `stream_handle` type.
- **Dependencies:** Shared with backend driver implementation (not shown here); used by `wine_unix_call`/`__wine_unix_call`.
- **Integration role:** Defines all cross-boundary RPC payloads and expected result fields (`HRESULT`, counts, buffers).
- **Risks:** Tight ABI coupling: any struct/layout/function-order mismatch between sides causes subtle breakage.
- **Study notes:** Function IDs are positional (`enum unix_funcs`), so append-only discipline is critical for compatibility.

