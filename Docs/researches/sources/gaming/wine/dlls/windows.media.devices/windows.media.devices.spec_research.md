# Research: sources/gaming/wine/dlls/windows.media.devices/windows.media.devices.spec

Source group: `group-019671-0dd9f052ed15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.media.devices/Makefile.in`
- **Purpose:** Build recipe for the `windows.media.devices` Wine DLL.
- **Important symbols/configuration:**
  - `MODULE = windows.media.devices.dll`
  - `IMPORTS = combase` (COM/WinRT base dependency)
  - `SOURCES = classes.idl main.c`
- **Dependencies:** Wine build system + `combase`; IDL and C source are the only compilation inputs here.
- **Integration role:** Declares this DLL as a WinRT-facing module with generated interfaces from IDL plus implementation in `main.c`.
- **Risks:** Minimal at this layer; any missing behavior comes from source implementation, not this build file.
- **Study notes:** Confirms this is intentionally small/scaffolded and centered on activation + statics.

### `sources/gaming/wine/dlls/windows.media.devices/classes.idl`
- **Purpose:** Declares WinRT runtime class surface contributed by this DLL.
- **Important symbols/configuration:**
  - `#pragma makedep register` (registration-related build metadata generation)
  - `#pragma winrt ns_prefix`
  - `import "windows.media.devices.idl";`
  - `namespace Windows.Media.Devices { runtimeclass MediaDevice; }`
- **Dependencies:** Relies on `windows.media.devices.idl` for interface/type definitions.
- **Integration role:** Makes `Windows.Media.Devices.MediaDevice` activatable/discoverable through WinRT metadata pipeline.
- **Risks:** Very thin declaration; correctness depends on matching runtime activation behavior in `main.c`.
- **Study notes:** This file is metadata glue, not behavior; runtime semantics live in factory/statics implementation.

### `sources/gaming/wine/dlls/windows.media.devices/main.c`
- **Purpose:** Implements WinRT activation factory and `IMediaDeviceStatics` for `Windows.Media.Devices.MediaDevice`, backed partly by MMDevice APIs.
- **Important symbols/configuration:**
  - `struct windows_media_devices` combines `IActivationFactory` + `IMediaDeviceStatics` with shared refcount.
  - `AudioDeviceRole_to_ERole()` maps WinRT role to Core Audio role (`Communications` -> `eCommunications`, default -> `eMultimedia`).
  - `get_default_device_id()` resolves default render/capture endpoint via `IMMDeviceEnumerator`, builds WinRT-style device ID string, returns `HSTRING`.
  - Exported entry points:
    - `DllGetActivationFactory()` returns singleton factory.
    - `DllGetClassObject()` currently unsupported (`CLASS_E_CLASSNOTAVAILABLE`).
- **Dependencies:**
  - COM/WinRT: `objbase.h`, `activation.h`, `windows.foundation.h`, `windows.media.devices.h`
  - Audio device stack: `mmdeviceapi.h`, `CLSID_MMDeviceEnumerator`, `IMMDeviceEnumerator`, `IMMDevice`
  - String/GUID helpers: `WindowsCreateString`, `StringFromGUID2`, device interface GUIDs.
- **Integration role:** Bridges WinRT `MediaDevice` static calls to Wine/CoreAudio endpoint discovery; exposes enough for apps querying default audio capture/render IDs.
- **Risks:**
  - Many WinRT methods are stubs (`E_NOTIMPL`) including selectors, activation, metadata methods.
  - `DllGetActivationFactory()` ignores `classid` and does not validate output pointer.
  - `QueryInterface()` and other methods assume non-null output pointers.
  - `get_default_device_id()` does not check `malloc` result before `wcscpy/wcscat`.
  - Event add/remove methods return dummy token `1` with no handler tracking (no real notifications).
- **Study notes:** Functional scope is narrow: default endpoint ID retrieval works; broader WinRT contract is incomplete and may satisfy only apps with limited usage paths.

### `sources/gaming/wine/dlls/windows.media.devices/windows.media.devices.spec`
- **Purpose:** Defines DLL export table for Wine loader.
- **Important symbols/configuration:**
  - Private stdcall exports:
    1. `DllCanUnloadNow()`
    2. `DllGetActivationFactory(ptr ptr)`
    3. `DllGetClassObject(ptr ptr ptr)`
- **Dependencies:** Must match implemented exports/signatures in C sources and Wine loader expectations.
- **Integration role:** Exposes COM/WinRT entry points required for activation and object/class factory lookup.
- **Risks:** `DllCanUnloadNow` is exported but not shown in provided source; likely provided elsewhere/generated, but mismatch risk exists if absent.
- **Study notes:** Confirms this module is intended for internal/runtime activation paths (`-private`), not broad public API surface.

