# Research: sources/gaming/wine/dlls/winmm/winmm_res.rc

Source group: `group-019783-3892e1126917`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winmm/waveform.c`

- **Purpose:** Core Wine `winmm` implementation for `waveOut*`, `waveIn*`, and major `mixer*` behaviors, backed by WASAPI (`IAudioClient`) plus optional ACM format conversion.
- **Important symbols/configuration:**
  - `WINMM_Device`, `WINMM_MMDevice`: runtime per-open-stream state vs per-endpoint state.
  - Handle packing (`WINMM_MakeHWAVE` / `WINMM_DecomposeHWAVE`): 16-bit-compatible encoded pseudo-handles with mapper/device indices.
  - Globals for endpoint maps and mapper routing: `g_out_map`, `g_in_map`, `g_*_mapper_devices`, `g_*_voicecom_id`.
  - Device thread infra: `g_devices_thread`, `g_devices_hwnd`, `g_devthread_token`, `g_device_handles`.
  - Audio client buffer config: `AC_BUFLEN` (100ms shared-mode event-driven stream).
- **Dependencies:**
  - Windows MMDevice/WASAPI COM: `IMMDeviceEnumerator`, `IMMDevice`, `IAudioClient`, render/capture/clock/volume/session interfaces.
  - ACM conversion API (`msacm.h`) for fallback PCM remapping.
  - WinMM callback model (`DriverCallback`) and mixer/wave header semantics (`WAVEHDR`, `MIXER*`).
- **Integration role:**
  - Public exported wave/mixer APIs (declared in `winmm.spec`) are implemented here and bridge app-level WinMM calls to modern audio backend.
  - Handles default-device changes (`IMMNotificationClient`) and reroutes active mapper streams (`reroute_mapper_device`).
  - Supplies mixer control abstraction (volume/mute) using `ISimpleAudioVolume`.
- **Risks / edge cases:**
  - Complex lock/thread interactions (`device->lock`, `mmdevice->lock`, `g_devthread_lock`) with callback reentrancy constraints.
  - Potential lifecycle hazards around async device re-route while buffers are in flight.
  - Format-mapping path depends on ACM prepare/convert state in `WAVEHDR::reserved`; misuse can break prep/unprep contract.
  - Some mixer controls are stubbed/unclear (`FIXME` for software-side controls and TARGETTYPE handling).
- **Study notes:**
  - Trace open/close and data-path in order: `waveOutOpen` → `WOD_Open` → `WINMM_OpenDevice` → `WOD_PushData`.
  - For capture, follow `waveInAddBuffer` + event thread path to `WID_PullData`/`WID_PullACMData`.
  - Mapper/default-device behavior is centered in map arrays and `notif_OnDefaultDeviceChanged`.
  - Good audit targets: lock ordering, `g_devthread_token` balancing, and error cleanup symmetry in open paths.

## `sources/gaming/wine/dlls/winmm/winemm.h`

- **Purpose:** Internal shared header for `winmm`/`mmsystem` driver framework and multimedia object bookkeeping.
- **Important symbols/configuration:**
  - Driver metadata: `WINE_DRIVER`, `WINE_MM_DRIVER_PART`, `WINE_MM_DRIVER`.
  - Open-instance structures: `WINE_MLD`, wrappers `WINE_WAVE`, `WINE_MIDI`, `WINE_MIXER`.
  - MCI/MMIO runtime structs: `WINE_MCIDRIVER`, `IOProcList`, `WINE_MMIO`.
  - Driver type constants: `MMDRV_AUX`, `MMDRV_MIXER`, `MMDRV_MIDIIN`, `MMDRV_MIDIOUT`, `MMDRV_WAVEIN`, `MMDRV_WAVEOUT`.
- **Dependencies:** `windef.h`, `winbase.h`, `mmddk.h`; function contracts for `MMDRV_*`, `DRIVER_*`, `MCI_SendCommand`, callback validation, waveform teardown.
- **Integration role:** Contract layer connecting `winmm.c` high-level APIs with driver-manager modules and waveform subsystem teardown (`WINMM_DeleteWaveform`).
- **Risks / edge cases:** Bitfields/flags and handle-type assumptions are legacy-sensitive; wrong `MMDRV_*` type routing can misdispatch driver messages.
- **Study notes:** Use as the type/prototype map before tracing `MMDRV_Open/Message/Close` call chains in source files.

## `sources/gaming/wine/dlls/winmm/winmm.c`

- **Purpose:** Main WinMM DLL logic: process attach/detach lifecycle, callback validation, aux/midi API plumbing, MIDI stream engine, mmTask APIs.
- **Important symbols/configuration:**
  - Globals: `hWinMM32Instance`, `WINMM_cs`, `psLastEvent`.
  - `WINMM_CheckCallback`: compatibility gating for callback styles by subsystem.
  - MIDI stream runtime: `WINE_MIDIStream`, RB-tree registry (`wine_midi_streams`), thread message protocol (`WINE_MSM_*`).
  - Conversion/position helpers: `MMSYSTEM_MidiStream_Convert`, `midistream_get_current_pulse`, `midiStreamPosition`.
- **Dependencies:**
  - Internal driver APIs from `winemm.h` (`MMDRV_*`, `DRIVER_*`, `MCI_SendCommand`).
  - Windows threading/messaging primitives for MIDI stream player thread.
- **Integration role:**
  - Entry point `DllMain` performs subsystem startup/shutdown and calls `WINMM_DeleteWaveform()` from `waveform.c`.
  - Implements many exports listed in `winmm.spec` (aux/midi/midistream/task functions), delegating to installed multimedia drivers.
- **Risks / edge cases:**
  - MIDI stream thread coordination can deadlock/misorder if posted messages/events fail.
  - Legacy compatibility behavior includes explicit hacks/stubs (`FIXME`) that may diverge from native Windows in corner cases.
  - Teardown sequencing in `DLL_PROCESS_DETACH` must remain consistent to avoid leaked handles or callbacks during unload.
- **Study notes:**
  - For MIDI stream behavior, follow: `midiStreamOpen` → player thread loop → `midiStreamOut` queued headers → stop/pause/restart control messages.
  - For non-wave APIs, most functions are thin wrappers over `MMDRV_Get` + `MMDRV_Message`.

## `sources/gaming/wine/dlls/winmm/winmm.rc`

- **Purpose:** String resources for WinMM error messages and basic mixer UI labels.
- **Important symbols/configuration:**
  - `STRINGTABLE` entries for `MMSYSERR_*`, `WAVERR_*`, `MIDIERR_*`, and large `MCIERR_*` set.
  - Mixer-facing labels: `IDS_MAPPER_NAME`, `IDS_VOLUME`, `IDS_MASTER_VOLUME`, `IDS_MUTE`.
- **Dependencies:** `resource.h` IDs and runtime `LoadStringW` usage in C code (e.g., error text APIs and mixer capability names).
- **Integration role:** Backing data for `waveOutGetErrorTextW/A`, `midiOutGetErrorTextW/A`, and mapper/mixer naming shown to applications.
- **Risks / edge cases:** Incorrect/changed IDs or text mismatches can break compatibility tests expecting specific wording or non-empty labels.
- **Study notes:** Cross-check with call sites in `waveform.c` and `winmm.c` where `LoadStringW` is used.

## `sources/gaming/wine/dlls/winmm/winmm.spec`

- **Purpose:** Export definition file mapping WinMM ordinals/names to implementations, aliases, and stubs.
- **Important symbols/configuration:**
  - Declares stdcall exports for wave/midi/mixer/aux/mmio/mci/time/joystick/task APIs.
  - Alias mappings (for example `waveInGetErrorText*` → `waveOutGetErrorText*`, `DrvClose` → `CloseDriver`).
  - Explicit stubs and commented legacy/internal exports.
- **Dependencies:** Must stay aligned with implemented function signatures in `winmm.c`, `waveform.c`, and related modules.
- **Integration role:** ABI contract for applications loading `winmm.dll`; critical for binary compatibility.
- **Risks / edge cases:** Signature or ordinal drift causes hard runtime breakage; alias mistakes can silently route to wrong semantics.
- **Study notes:** Use this file as the authoritative exported surface when scoping what code paths are externally reachable.

## `sources/gaming/wine/dlls/winmm/winmm_res.rc`

- **Purpose:** Resource command tables and strings for MCI command parser vocabulary and multimedia constants.
- **Important symbols/configuration:**
  - Large `RCDATA` command grammars (`CORE`, `WAVEAUDIO`, `CDAUDIO`, `SEQUENCER`, `ANIMATION`, `OVERLAY`, etc.).
  - `STRINGTABLE` mappings for MCI device types, modes, formats, and sequencer terms.
  - Local define `MCI_DWORD_PTR` used in command metadata.
- **Dependencies:** Consumed by MCI subsystem command/resource loading paths (`mciLoadCommandResource`, parser internals elsewhere in `winmm`).
- **Integration role:** Data-driven command decoding for MCI textual/command interfaces; complements procedural MCI handling in code.
- **Risks / edge cases:** Incorrect flag/constant encoding in tables can alter parser behavior without compile-time detection.
- **Study notes:** Treat as declarative protocol data; when debugging MCI parse anomalies, compare expected token→flag mapping here first.

