# Research: sources/gaming/wine/dlls/mmdevapi/tests/mmdevapi_tests_private.h

Source group: `group-019032-1bf61c1112b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mmdevapi/tests/Makefile.in`
- **Purpose:** Defines the `mmdevapi.dll` test module build inputs for Wine’s test harness.
- **Important symbols/config:** `TESTDLL = mmdevapi.dll`; `IMPORTS = ole32 version user32 advapi32 winmm`; `SOURCES` lists `capture.c`, `dependency.c`, `mmdevenum.c`, `propstore.c`, `render.c`, `spatialaudio.c`.
- **Dependencies:** Pulls COM/audio/runtime pieces via imported DLLs; links all listed test units into one test DLL.
- **Integration role:** Acts as the manifest and linkage contract for this test suite.
- **Risks:** Missing/incorrect source or import entries silently drop coverage or break specific COM/audio tests.
- **Study notes:** Use this file first to understand test surface and execution partitioning.

### `sources/gaming/wine/dlls/mmdevapi/tests/capture.c`
- **Purpose:** Exercises capture-side WASAPI behavior (`IAudioClient` + `IAudioCaptureClient`) and related session/volume/marshal/format paths.
- **Important symbols/config:** Global `mme`, `dev`; `D3D11_ERROR_4E` workaround; key test blocks: `test_uninitialized`, `read_packets`, `test_capture`, `test_audioclient`, `test_format(s)`, volume tests, `test_marshal`, `test_render_loopback`; `START_TEST(capture)` orchestrates.
- **Dependencies:** `mmdeviceapi.h`, `audioclient.h`, COM (`CoCreateInstance`, `IMMDevice_Activate`), helper API from `mmdevapi_tests_private.h` (`fill_wave_formats`, `validate_fmt`, `push_format_context`).
- **Integration role:** Validates capture packet semantics, discontinuity signaling, buffer ordering rules, format negotiation, and API parity vs Windows behavior.
- **Risks:** Heavy timing/backend sensitivity (`Sleep`, event waits, `todo_wine_if`, `broken(...)`); behavior differs across Pulse/ALSA/CoreAudio and Windows versions.
- **Study notes:** `read_packets()` is central for buffer state machine expectations; format matrix assertions depend on helper-generated fuzz cases.

### `sources/gaming/wine/dlls/mmdevapi/tests/dependency.c`
- **Purpose:** Verifies mmdevapi endpoint activation triggers expected dependency loading and interface bridging.
- **Important symbols/config:** `START_TEST(dependency)`; activates `IID_IDirectSound8` and `IID_IBaseFilter` from an `IMMDevice`; checks module presence (`dsound.dll`, `quartz.dll`) and class identity (`CLSID_DSoundRender`).
- **Dependencies:** COM activation via `mmdeviceapi`; DirectSound (`dsound.h`) and DirectShow (`dshow.h`).
- **Integration role:** Confirms interop paths from MMDevice endpoints to legacy audio stacks.
- **Risks:** Assumes module-not-preloaded initial state; environment contamination can cause false failures.
- **Study notes:** Useful for diagnosing loader/registration regressions, not for stream timing semantics.

### `sources/gaming/wine/dlls/mmdevapi/tests/mmdevapi_tests_private.h`
- **Purpose:** Shared private test declarations/helpers for render/capture format stress tests.
- **Important symbols/config:** `struct wave_format { WAVEFORMATEXTENSIBLE format; const char *additional_context; }`; externs `wave_formats`, `wave_format_count`; helper `push_format_context()`; declarations `validate_fmt()`, `fill_wave_formats()`.
- **Dependencies:** `wine/test.h`, `audioclient.h`; assumes implementations provided elsewhere (render unit here).
- **Integration role:** Standardizes format-case generation/labeling and expected-result logic reused by multiple test files.
- **Risks:** `push_format_context()` indexes `format_str` by format IDs; unsupported/unexpected tags can produce weak context labeling.
- **Study notes:** Key connective layer for understanding why capture/render format tests share expectations.

### `sources/gaming/wine/dlls/mmdevapi/tests/mmdevenum.c`
- **Purpose:** Tests `IMMDeviceEnumerator`/`IMMDeviceCollection` contracts, notification registration, async activation API behavior, and basic topology activation.
- **Important symbols/config:** Global `g_num_mmdevs`, `g_device_path`; async handler state in `async_activate_test`; callback vtables for `IActivateAudioInterfaceCompletionHandler` and `IMMNotificationClient`; `test_ActivateAudioInterfaceAsync()`, `test_DeviceTopology()`.
- **Dependencies:** `mmdeviceapi`, `audioclient`, `spatialaudioclient`, `audiopolicy`, `devicetopology`, plus dynamic lookup of `ActivateAudioInterfaceAsync` (name and ordinal 17).
- **Integration role:** Covers enumeration correctness, callback lifecycle/threading, and modern async endpoint activation semantics.
- **Risks:** Uses shared global async state and timing waits; behavior intentionally branches for OS differences (`win <= 7/8` paths).
- **Study notes:** Good reference for edge-case HRESULT expectations and async COM callback invariants in mmdevapi.

### `sources/gaming/wine/dlls/mmdevapi/tests/propstore.c`
- **Purpose:** Validates endpoint property store read semantics and selected write/registry behavior (especially WOW64 view handling).
- **Important symbols/config:** `test_propertystore`, `test_deviceinterface`, `test_getat`, `test_setvalue_on_wow64`; keys like `PKEY_AudioEndpoint_GUID`, `PKEY_AudioEngine_DeviceFormat`, `DEVPKEY_*`.
- **Dependencies:** `mmdeviceapi`, `devpkey`, KS audio format headers, Win32 registry APIs, optional `IsWow64Process`.
- **Integration role:** Ensures device metadata/property projection aligns with Windows expectations, including format blob structure and key availability.
- **Risks:** Write tests may require HKLM permissions (`E_ACCESSDENIED` path); registry layout/version differences are explicitly tolerated in places.
- **Study notes:** Strong source for property-key-level behavior, variant typing, and cross-bitness registry expectations.

### `sources/gaming/wine/dlls/mmdevapi/tests/render.c`
- **Purpose:** Comprehensive render-side WASAPI suite: initialization/contracts, event mode, padding/clock behavior, sessions, volume interfaces, marshalling, endpoint volume, rate adjust, and format fuzzing.
- **Important symbols/config:** Globals `mme`, `dev`, `hexcl`, `win10`; tone generator `wave_generate_tone`; format corpus builders (`fill_wave_formats`, `validate_fmt`, `push_wave_format*`); extensive test blocks (`test_audioclient`, `test_clock`, `test_session_creation`, `test_worst_case`, etc.).
- **Dependencies:** Core COM/mmdevapi + `audioclient`, `audiopolicy`, `endpointvolume`, `mmsystem`; shared header for cross-file format context.
- **Integration role:** Primary behavioral oracle for Wine’s render pipeline compatibility, including many historical Windows/driver quirks.
- **Risks:** High flakiness potential from real-time timing, buffer race windows, backend divergence, and OS-version-specific HRESULTs; many `todo_wine`, `flaky`, `broken` guards.
- **Study notes:** This file defines shared format validation logic consumed by other tests; read `validate_fmt()` and `test_format()` first when debugging format regressions.

### `sources/gaming/wine/dlls/mmdevapi/tests/spatialaudio.c`
- **Purpose:** Tests `ISpatialAudioClient` support: format enumeration/validation, stream activation parameters, static/dynamic object activation rules, buffer lifecycle, and update loop semantics.
- **Important symbols/config:** Globals `sac`, `max_dyn_count`, `event`, `format`; activation builder `fill_activation_params`; notify stub `NotifyObject`; key tests `test_formats`, `test_stream_activation`, `test_audio_object_activation`, `test_audio_object_buffers`.
- **Dependencies:** `mmdeviceapi`, `spatialaudioclient`, `mmsystem` (timer resolution), COM endpoint activation.
- **Integration role:** Extends mmdevapi coverage into Windows spatial audio object model and stream update protocol.
- **Risks:** Event-driven/timing-sensitive; dynamic object support is environment-dependent (Windows Sonic/configuration); several `todo_wine` markers indicate incomplete parity.
- **Study notes:** Buffer/update ordering tests are the most protocol-revealing part; failures here often indicate state-machine bugs rather than pure format issues.

