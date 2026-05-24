# Research: sources/gaming/wine/dlls/sapi/tests/automation.c

Source group: `group-019400-e35b5591357f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/sapi/tests/Makefile.in`
- **Purpose:** Defines the SAPI test module build for Wine (`sapi.dll` tests).
- **Important symbols/configuration:** `TESTDLL = sapi.dll`; `IMPORTS = ole32 oleaut32 user32 advapi32 winmm`; sources: `automation.c`, `mmaudio.c`, `resource.c`, `stream.c`, `token.c`, `tts.c`.
- **Dependencies:** COM/OLE (`ole32`, `oleaut32`), registry/security (`advapi32`), window/message support (`user32`), multimedia audio device APIs (`winmm`).
- **Integration role:** Aggregates multiple behavioral conformance tests for SAPI COM classes/interfaces into one DLL test target.
- **Risks:** Missing import behavior or platform audio/registry differences can make individual tests flaky or `todo_wine`.
- **Study notes:** Use this file first to understand coverage scope and external subsystem touchpoints.

## `sources/gaming/wine/dlls/sapi/tests/automation.c`
- **Purpose:** Minimal COM interface exposure test for `CLSID_SpFileStream`.
- **Important symbols/configuration:** `test_interfaces()`, `START_TEST(automation)`, interfaces tested: `ISpeechFileStream`, `IUnknown`, `IDispatch`, `ISpeechBaseStream`, `ISpStream`.
- **Dependencies:** `sapiddk.h`, `sperror.h`, COM initialization (`CoInitialize/CoUninitialize`).
- **Integration role:** Baseline automation compatibility check for SpFileStream’s interface map.
- **Risks:** Low functional depth; mostly creation/QI success checks.
- **Study notes:** Good entry point for expected interface availability and COM activation contract.

## `sources/gaming/wine/dlls/sapi/tests/mmaudio.c`
- **Purpose:** Validates `SpMMAudioOut` behavior (interface support, device ID handling, format handling, runtime output state machine).
- **Important symbols/configuration:**  
  - GUIDs: `SPDFID_Text`, `SPDFID_WaveFormatEx`  
  - Tests: `test_interfaces`, `test_device_id`, `test_formats`, `test_audio_out`  
  - State transitions: `SPAS_CLOSED`, `SPAS_RUN`, `SPAS_STOP`  
  - Expected errors: `E_INVALIDARG`, `SPERR_DEVICE_BUSY`, `SP_AUDIO_STOPPED`.
- **Dependencies:** `winmm` (`waveOutGetNumDevs`, `WAVE_MAPPER`), synchronization (`EventHandle`, `WaitForSingleObject`), timing (`Sleep`, `GetTickCount`).
- **Integration role:** Exercises SAPI audio backend behavior used by voice output pipeline and stream writes.
- **Risks:** Hardware/device-count dependent paths; timing-based assertions (`200–800 ms`) can be flaky; several `todo_wine` expectations indicate known implementation gaps.
- **Study notes:** Captures default PCM assumptions (mono, 22050 Hz, 16-bit) and mutability constraints while running.

## `sources/gaming/wine/dlls/sapi/tests/resource.c`
- **Purpose:** Tests `SpResourceManager` creation semantics and interface availability.
- **Important symbols/configuration:** `test_interfaces`; checks dual `CoCreateInstance` behavior, `IUnknown`, and rejection of `IDispatch`.
- **Dependencies:** COM class `CLSID_SpResourceManager`, `ISpResourceManager`.
- **Integration role:** Verifies whether manager behaves like a shared singleton and non-automation COM object.
- **Risks:** Pointer-identity expectations are `todo_wine` and may vary by implementation details.
- **Study notes:** Useful for understanding object lifetime/sharing assumptions in higher-level SAPI components.

## `sources/gaming/wine/dlls/sapi/tests/stream.c`
- **Purpose:** Tests `SpStream` interface surface plus initialized/uninitialized/closed lifecycle behavior.
- **Important symbols/configuration:**  
  - `EXPECT_REF` helper for reference-count checks  
  - `test_interfaces` for `ISpStream`, `IStream`, `ISequentialStream`, `ISpStreamFormat`  
  - `test_spstream` for `SetBaseStream`, `GetFormat`, `Close`, and IStream-method forwarding/error mapping.
- **Dependencies:** `SpMMAudioOut` as base `IStream`; SAPI error constants (`SPERR_UNINITIALIZED`, `SPERR_STREAM_CLOSED`, etc.).
- **Integration role:** Bridges generic stream semantics to SAPI-specific stream wrapper behavior used by voice/audio pipeline.
- **Risks:** Multiple `todo_wine` markers show incomplete `SpMMSysAudio` IStream implementation; behavior differs pre/post close.
- **Study notes:** Important for state machine contracts: one-time init, closed-stream error consistency, and partial `E_NOTIMPL` surface.

## `sources/gaming/wine/dlls/sapi/tests/token.c`
- **Purpose:** Comprehensive registry-token subsystem coverage (data keys, categories, token enumeration/filtering/sorting, object token automation, default token resolution, object instantiation via token CLSID).
- **Important symbols/configuration:**  
  - Registry roots under `HKCU\Software\Winetest\sapi` and `HKLM\Software\Winetest\sapi`  
  - Test token category path: `test_cat`  
  - Custom class registration: `CLSID_TestClass`, `test_class_cf`  
  - Major tests: `test_data_key`, `setup_test_voice_tokens`, `test_token_category`, `test_token_enum`, `test_default_token_id`, `test_object_token`, `tests_token_voices`.
- **Dependencies:** Heavy `advapi32` registry usage (`RegCreateKeyEx`, `RegGetValueW`, `RegDeleteTreeA`), COM class factories, automation (`IDispatch`, `ISpeechObjectToken(s)`), variant enumeration.
- **Integration role:** Validates discovery/filtering of voice tokens and token-driven instantiation path used by `SpVoice` and other SAPI components.
- **Risks:** Requires writable registry areas; admin-sensitive branches (`E_ACCESSDENIED`); environment-dependent expectations for existing system categories/tokens; many compatibility branches (`broken`, `skip`, `todo_wine`).
- **Study notes:** Central file for understanding SAPI token query language (`Vendor=...`, `!=`, multi-attribute constraints), sort behavior, and COM automation parity.

## `sources/gaming/wine/dlls/sapi/tests/tts.c`
- **Purpose:** Deep test suite for `SpVoice` and SSML parsing/rendering behavior, including a custom fake TTS engine.
- **Important symbols/configuration:**  
  - Custom engine/class factory: `struct test_engine`, `CLSID_TestEngine`, `test_engine_cf`  
  - Helpers: `copy_frag_list`, `reset_engine_params`, `make_sin_data`, fragment assertion macros  
  - Main tests: `test_spvoice`, `test_spvoice_ssml`, `test_interfaces`  
  - SSML flags and modes: `SPF_IS_XML`, `SPF_PARSE_SSML`, `SPF_ASYNC`, `SPF_PURGEBEFORESPEAK`.
- **Dependencies:** COM, SAPI engine/site interfaces (`ISpTTSEngine`, `ISpTTSEngineSite`), audio device presence (`waveOutGetNumDevs`), in-memory streams (`CreateStreamOnHGlobal`), math (`sin`) for waveform synthesis, registry token setup under `HKLM\Software\Microsoft\Speech\Voices\Tokens\WinetestVoice`.
- **Integration role:** End-to-end validation of voice selection, output routing, async behavior, resampling path, automation dispatch/type info, and SSML prosody-to-fragment state translation.
- **Risks:** Timing-sensitive assertions (`WaitUntilDone`, measured durations), device-dependent skips, OS-version divergences (`broken` branches), registry write permission requirements, locale/text offset edge cases (including surrogate pair handling).
- **Study notes:** Most valuable file for semantic behavior: implicit MTA side effects from `SetOutput`, fragment generation rules, and detailed mappings for `prosody` rate/volume/pitch normalization.

