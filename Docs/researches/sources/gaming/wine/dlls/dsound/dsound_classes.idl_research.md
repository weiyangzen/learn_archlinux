# Research: sources/gaming/wine/dlls/dsound/dsound_classes.idl

Source group: `group-018788-fe70ce8655c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dsound/Makefile.in`
- **Purpose:** Build recipe for `dsound.dll` (Wine DirectSound implementation) and its import library `dsound`.
- **Important config/symbols:** `MODULE`, `IMPORTLIB`, `IMPORTS`, version metadata (`VER_*`), and `SOURCES` list defining compilation units.
- **Dependencies:** Links against `dxguid`, `uuid`, `winmm`, `ole32`, `advapi32`, `user32`.
- **Integration role:** Declares the full DirectSound feature surface by composing playback, capture, conversion, mixer, duplex, 3D, property-set, and COM registration units.
- **Risks:** Build/link failures if source list and exported APIs drift; ABI/version metadata mismatches can affect app compatibility.
- **Study notes:** Use this as the module map; it is the quickest way to identify architectural boundaries and cross-file ownership.

## `sources/gaming/wine/dlls/dsound/buffer.c`
- **Purpose:** Core `IDirectSoundBuffer8` implementation for secondary buffers, plus `IDirectSoundNotify` and `IKsPropertySet` support.
- **Important symbols/configuration:** `IDirectSoundBufferImpl_*` methods, `IDirectSoundNotifyImpl_*`, `secondarybuffer_create/destroy`, `IDirectSoundBufferImpl_Duplicate`, vtables `dsbvt`, `dsnvt`, `iksbvt`.
- **Dependencies:** Uses `dsound_private.h` internals and calls into `primary.c` (`primarybuffer_SetFormat`), `mixer.c` (`DSOUND_RecalcFormat`, `DSOUND_RecalcVolPan`, `DSOUND_CheckEvent`), `sound3d.c` (`DSOUND_Calc3DBuffer`), COM/DMO (`CoCreateInstance`, `IMediaObject*`) for FX.
- **Integration role:** This is the per-buffer control plane (play/stop/lock/unlock/format/frequency/pan/volume/events) used by the mixing thread and device layer.
- **Risks:** Complex refcounting across multiple COM faces (`ref/refn/ref3D/refiks/numIfaces`), lock ordering between buffer/device lists, and overwrite timing logic (`commit_next_chunk`) are race-prone areas.
- **Study notes:** Focus on lifecycle invariants first (`numIfaces`, `buffer->ref`, `lockedbytes`), then playback state transitions (`STOPPED/STARTING/PLAYING`), then FX setup constraints (`STATE_STOPPED`, unlocked buffer required).

## `sources/gaming/wine/dlls/dsound/capture.c`
- **Purpose:** DirectSound capture path: `IDirectSoundCapture`, `IDirectSoundCaptureBuffer8`, notifications, and capture worker thread.
- **Important symbols/configuration:** `DirectSoundCaptureDevice`, `IDirectSoundCaptureBufferImpl`, `DSOUND_capture_thread`, `DSOUND_capture_data`, `capture_CheckNotify`, creation paths `DirectSoundCaptureCreate*`.
- **Dependencies:** WASAPI via `IMMDevice`, `IAudioClient`, `IAudioCaptureClient`; shared helpers `GetDeviceID`, `get_mmdevice`, `DSOUND_CopyFormat`; synchronization via `CRITICAL_SECTION` and events.
- **Integration role:** Bridges legacy DirectSound capture API onto event-driven shared-mode WASAPI capture and exposes ring-buffer semantics/apps notifications.
- **Risks:** Single-capture-buffer limitation, state-machine edge cases (`STARTING/CAPTURING/STOPPING`), thread shutdown ordering, and several stubs (`FX`, `GetObjectInPath`) can affect app behavior.
- **Study notes:** Track capture state transitions and write pointer evolution (`write_pos_bytes`); verify notification semantics for wraparound and `DSBPN_OFFSETSTOP`.

## `sources/gaming/wine/dlls/dsound/dsound.c`
- **Purpose:** DirectSound playback COM object and device orchestration (`IDirectSound`/`IDirectSound8`).
- **Important symbols/configuration:** `IDirectSoundImpl`, `DirectSoundDevice_Create/Initialize/destroy`, `DirectSoundDevice_CreateSoundBuffer`, `DuplicateSoundBuffer`, `DirectSoundDevice_AddBuffer/RemoveBuffer`, `DSOUND_ParseSpeakerConfig`.
- **Dependencies:** `dsound_private.h` internals, `primary.c` device open/close and primary buffer, `buffer.c` secondary creation/duplication, WASAPI device access helpers from `dsound_main.c`.
- **Integration role:** Central runtime owner for render device resources, mix thread lifecycle, capability reporting, cooperative level, and buffer object creation policy.
- **Risks:** Buffer list mutation under concurrent mix, partial support for cooperative levels, strict format validation differences vs native behavior, and cleanup while active playback.
- **Study notes:** Read `DirectSoundDevice_CreateSoundBuffer` carefully; it encodes most compatibility rules (primary vs secondary, 3D constraints, format gatekeeping).

## `sources/gaming/wine/dlls/dsound/dsound.spec`
- **Purpose:** Export table for the DLL’s stdcall entry points and private COM DLL hooks.
- **Important symbols/configuration:** Exports include `DirectSoundCreate*`, capture enumerate/create APIs, `GetDeviceID`, `DirectSoundFullDuplexCreate`, plus `DllGetClassObject` and registration/unregistration.
- **Dependencies:** Must align with implementations across `dsound.c`, `capture.c`, `duplex.c`, `dsound_main.c`.
- **Integration role:** Defines ABI boundary seen by Windows applications and loaders.
- **Risks:** Ordinal/signature drift breaks binary compatibility; wrong export-private mapping breaks COM activation or app linking.
- **Study notes:** Use this file to verify public surface completeness during refactors.

## `sources/gaming/wine/dlls/dsound/dsound_classes.idl`
- **Purpose:** COM class declarations and registration metadata for dsound coclasses.
- **Important symbols/configuration:** Coclasses for `DirectSound`, `DirectSound8`, `DirectSoundCapture`, `DirectSoundCapture8`, `DirectSoundFullDuplex`, `DirectSoundBufferConfig`; UUIDs and `threading(both)`.
- **Dependencies:** Used by Wine build/registration pipeline (`#pragma makedep register`) and class factory logic in `dsound_main.c`.
- **Integration role:** Ties CLSIDs to expected interface contracts and supports COM activation (`DllGetClassObject` path).
- **Risks:** UUID mismatch with runtime class table would cause activation failures.
- **Study notes:** Cross-check CLSIDs here against `DSOUND_CF[]` in `dsound_main.c`.

## `sources/gaming/wine/dlls/dsound/dsound_convert.c`
- **Purpose:** Sample format conversion, channel mapping, float-domain accumulation, and normalization helpers for mixing.
- **Important symbols/configuration:** `getbpp[]`, `normfunctions[]`, converters `get8/16/24/32/getieee32`, emitters `put*`, downmix/upmix helpers (mono/stereo/quad/5.1/7.1), `mixieee32`.
- **Dependencies:** Function pointers and layout fields from `IDirectSoundBufferImpl`/`DirectSoundDevice` in `dsound_private.h`.
- **Integration role:** DSP utility layer used by mixer code to unify buffer formats into float mix buffers and back to device format.
- **Risks:** Precision/clipping behavior and heuristic downmix coefficients can deviate from native DS; endian and 24-bit handling are delicate.
- **Study notes:** Treat this as deterministic math layer; validate with channel-layout and clipping tests before touching coefficients.

## `sources/gaming/wine/dlls/dsound/dsound_main.c`
- **Purpose:** DLL-level glue: configuration, device enumeration, GUID mapping, class factory, and core DLL entry points.
- **Important symbols/configuration:** `setup_dsound_options` (`HelBuflen` registry), `GetDeviceID`, `enumerate_mmdevices`, `DirectSoundEnumerate*`, `DirectSoundCaptureEnumerate*`, class factory table `DSOUND_CF[]`, `DllGetClassObject`, `DllMain`.
- **Dependencies:** COM/MMDevice APIs (`IMMDeviceEnumerator`, property store keys), object creators from playback/capture/duplex paths.
- **Integration role:** Bridges modern MMDevice identity/enumeration to legacy DirectSound API expectations and wires COM activation.
- **Risks:** Global GUID array handling appears fragile (parameter passed by value in `enumerate_mmdevices`), COM init/uninit balance is subtle, and callback ordering affects app assumptions.
- **Study notes:** Audit enumeration memory ownership and lifetime first; comments indicate app compatibility constraints around GUID pointer validity.

## `sources/gaming/wine/dlls/dsound/dsound_private.h`
- **Purpose:** Internal contract header for all dsound translation units.
- **Important symbols/configuration:** Core structs (`DirectSoundDevice`, `IDirectSoundBufferImpl`, `BufferMemory`, `DSFilter`, `DSVOLUMEPAN`), state constants, function-pointer typedefs for conversion pipeline, and cross-module function declarations.
- **Dependencies:** Pulls in MMDevice/WASAPI/DMO headers and Wine list utilities.
- **Integration role:** Shared ABI for internal modules; defines locking primitives, buffer topology, mix-thread-visible fields, and exported internal helpers.
- **Risks:** High coupling; any field/layout change impacts many files. State alias (`STATE_PLAYING` and `STATE_CAPTURING` both `2`) is intentional but easy to misuse across playback/capture code.
- **Study notes:** Use this as the ground truth for data ownership and thread-safety design before reading individual C files.

## `sources/gaming/wine/dlls/dsound/duplex.c`
- **Purpose:** `IDirectSoundFullDuplex` implementation by aggregating playback (`IDirectSound8`) and capture (`IDirectSoundCapture8`) objects.
- **Important symbols/configuration:** `IDirectSoundFullDuplexImpl`, `IDirectSoundFullDuplexImpl_Initialize`, `DSOUND_FullDuplexCreate`, `DirectSoundFullDuplexCreate`.
- **Dependencies:** Calls into `IDirectSoundImpl_Create` and `IDirectSoundCaptureImpl_Create`; then initializes both and creates render/capture buffers.
- **Integration role:** Compatibility façade for apps expecting single-object full-duplex setup.
- **Risks:** Aggregation/refcount complexity, partial initialization rollback paths, and reliance on underlying capture/playback limitations (notably single capture buffer).
- **Study notes:** Validate error unwinding and reference release loops; this file is mostly orchestration logic rather than DSP/device logic.

