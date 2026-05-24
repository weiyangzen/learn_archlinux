# Research: sources/gaming/wine/dlls/sapi/sapi_classes.idl

Source group: `group-019399-02717007d4af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/sapi/Makefile.in`
- **Purpose:** Build definition for `sapi.dll` in Wine.
- **Important config/symbols:** `MODULE = sapi.dll`; `IMPORTS` includes COM/registry/UI libs; `DELAYIMPORTS = winmm mfplat` defers multimedia/media-foundation loading.
- **Dependencies:** Internal sources (`async.c`, `tts.c`, `token.c`, etc.) plus external Win32/COM/media libs.
- **Integration role:** Declares all compilation units and IDL/RC assets that together implement Wine’s SAPI COM server.
- **Risks:** Delay-loaded `winmm/mfplat` means runtime failure paths must be handled in TTS/audio code.
- **Study notes:** Map each source file to one CLSID/interface from `sapi_classes.idl` + `DllGetClassObject`.

## `sources/gaming/wine/dlls/sapi/async.c`
- **Purpose:** Generic async task queue used by SAPI components.
- **Important symbols:** `struct async_queue`, `struct async_task`; `async_start_queue`, `async_queue_task`, `async_wait_queue_empty`, `async_cancel_queue`; worker `async_worker`.
- **Dependencies:** Win32 sync primitives (events, critical sections, threadpool), COM init (`CoInitializeEx`), Wine list API.
- **Integration role:** Shared infrastructure for deferred cleanup/playback (`mmaudio.c`) and speech work scheduling (`tts.c`).
- **Risks:** Queue teardown correctness depends on `cancel/ready/empty` event sequencing; task callbacks must be heap-safe because queue frees tasks after `proc`.
- **Study notes:** Trace call sites that enqueue tasks to validate lifetime ownership of task payload structs.

## `sources/gaming/wine/dlls/sapi/automation.c`
- **Purpose:** Implements `SpFileStream` object skeleton exposing both automation (`ISpeechFileStream`) and native (`ISpStream`) interfaces.
- **Important symbols:** `struct file_stream`; dual vtables `file_stream_vtbl` and `spstream_vtbl`; factory `file_stream_create`.
- **Dependencies:** COM/QI patterns; `sapiddk.h` interface definitions.
- **Integration role:** Registered class factory target for `CLSID_SpFileStream` in `main.c`.
- **Risks:** Nearly all methods are `E_NOTIMPL`; callers expecting real file/stream behavior will fail.
- **Study notes:** Compare with `stream.c` (functional `ISpStream`) to identify minimal implementation delta needed for automation parity.

## `sources/gaming/wine/dlls/sapi/dispatch.c`
- **Purpose:** Lazy global typelib/typeinfo cache for automation `IDispatch`.
- **Important symbols:** `get_typeinfo(enum type_id, ITypeInfo**)`, `release_typelib()`, `tid_id[]`, globals `typelib/typeinfos`.
- **Dependencies:** `LoadRegTypeLib(LIBID_SpeechLib, 5,4)`, COM type library APIs, interlocked pointer exchange.
- **Integration role:** Used by automation wrappers in `token.c` and `tts.c` for `GetIDsOfNames/Invoke`.
- **Risks:** Global cache lifetime/thread-safety is coarse; no per-call locale variability.
- **Study notes:** Verify which automation interfaces are currently covered by `enum type_id`.

## `sources/gaming/wine/dlls/sapi/main.c`
- **Purpose:** DLL entry and COM class-object dispatch for SAPI classes.
- **Important symbols:** `DllGetClassObject`, `DllMain`, `struct class_factory`, static factories for `SpDataKey`, `SpVoice`, etc.
- **Dependencies:** COM class factory contract; constructors declared in `sapi_private.h`.
- **Integration role:** Central CLSID→constructor router for all implemented SAPI objects.
- **Risks:** No aggregation checks in `CreateInstance` path itself (delegated to constructors); `LockServer` is stub-like.
- **Study notes:** Keep CLSID coverage aligned with `sapi_classes.idl` and registration assets (`sapi.rgs`).

## `sources/gaming/wine/dlls/sapi/mmaudio.c`
- **Purpose:** Partial `SpMMAudioOut` implementation (`ISpMMSysAudio` + event/token interfaces) using `winmm`.
- **Important symbols:** `struct mmaudio`; `mmsysaudio_SetState/SetFormat/Write`; callback `wave_out_proc`; async cleanup task `free_out_buf_proc`.
- **Dependencies:** `winmm` waveOut APIs, async queue, SAPI audio interfaces/errors.
- **Integration role:** Default/explicit audio output stream for voice synthesis path in `tts.c`.
- **Risks:** Input flow unimplemented (`FLOW_IN`), many event/metadata methods stubbed, and correctness depends on pending-buffer accounting + callback timing.
- **Study notes:** Follow state machine (`SPAS_CLOSED/RUN`) and event signaling (`event`, `pending_buf_count`) for deadlock/regression hotspots.

## `sources/gaming/wine/dlls/sapi/resource.c`
- **Purpose:** Minimal `ISpResourceManager` object.
- **Important symbols:** `resource_manager_create`, `resource_manager_vtbl`.
- **Dependencies:** COM refcount/QI plumbing.
- **Integration role:** Exposed via `CLSID_SpResourceManager`; currently mostly placeholder.
- **Risks:** `QueryService/SetObject/GetObject` all `E_NOTIMPL`, so engine/resource sharing scenarios will fail.
- **Study notes:** Determine which SAPI clients rely on resource manager services to prioritize implementation.

## `sources/gaming/wine/dlls/sapi/sapi.rc`
- **Purpose:** Resource script registering `sapi.rgs` into the module resources.
- **Important symbols/config:** `1 WINE_REGISTRY sapi.rgs`.
- **Dependencies:** Wine registry resource mechanism.
- **Integration role:** Enables `DllRegisterServer`-driven registry population from `sapi.rgs`.
- **Risks:** Registration correctness entirely depends on `.rgs` content.
- **Study notes:** Validate installed registry keys against token discovery logic in `token.c`.

## `sources/gaming/wine/dlls/sapi/sapi.rgs`
- **Purpose:** Registry template for SAPI audio/token defaults and voice token roots.
- **Important symbols/config:** `DefaultDefaultTokenId` for `AudioInput/AudioOutput`; `TokenEnums\MMAudioIn/MMAudioOut` CLSID mapping; `Voices\Tokens\Wine Default Voice`.
- **Dependencies:** Windows registry hierarchy under `HKLM\Software\Microsoft\Speech`.
- **Integration role:** Feeds default token resolution (`GetDefaultTokenId`) and category enumeration.
- **Risks:** Uses `DefaultDefaultTokenId` fallback semantics; incomplete voice token metadata may limit engine creation.
- **Study notes:** Cross-check CLSID values and expected enum class implementations (input enum appears declared but not implemented here).

## `sources/gaming/wine/dlls/sapi/sapi.spec`
- **Purpose:** Export table for the SAPI DLL.
- **Important symbols:** `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` (`-private` stdcall exports).
- **Dependencies:** Wine spec/export system.
- **Integration role:** COM loader entrypoints and registration hooks.
- **Risks:** If registration/unregistration behavior diverges from resource content, COM activation issues surface.
- **Study notes:** Pair with implementation presence in compiled objects (especially unload policy).

## `sources/gaming/wine/dlls/sapi/sapi_classes.idl`
- **Purpose:** COM coclass declarations for SAPI objects/progids.
- **Important symbols:** `SpDataKey`, `SpObjectTokenEnum`, `SpObjectToken`, `SpStream`, `SpVoice`, `SpFileStream`, `SpMMAudioOut` UUID/progid/threading metadata.
- **Dependencies:** `sapiddk` class/interface identities; registration tooling via `#pragma makedep register`.
- **Integration role:** Authoritative class metadata aligned with `DllGetClassObject` routing.
- **Risks:** Comment notes typelib classes not auto-registered; runtime activation relies on alternative registration paths.
- **Study notes:** Ensure every coclass has corresponding constructor and practical method coverage.

## `sources/gaming/wine/dlls/sapi/sapi_private.h`
- **Purpose:** Internal shared declarations for SAPI module.
- **Important symbols:** async structs/APIs, constructor prototypes, `enum type_id`, `get_typeinfo`, `parse_sapi_xml`, helper `isxmlspace`.
- **Dependencies:** `sapiddk.h`, Wine list.
- **Integration role:** Cross-file contract glue between object implementations.
- **Risks:** Central ABI for module internals; signature drift can silently break multiple units.
- **Study notes:** Use as a map of implemented object factories and shared subsystems.

## `sources/gaming/wine/dlls/sapi/sapi_typelib.idl`
- **Purpose:** Typelib build registration unit.
- **Important symbols/config:** `#pragma makedep regtypelib`; includes `sapi.idl`.
- **Dependencies:** IDL/type library generation pipeline.
- **Integration role:** Provides type information expected by automation dispatch cache (`dispatch.c`).
- **Risks:** Version/interface mismatch with `LoadRegTypeLib(..., 5, 4, ...)` breaks automation calls.
- **Study notes:** Track typelib versioning assumptions in `get_typeinfo`.

## `sources/gaming/wine/dlls/sapi/stream.c`
- **Purpose:** Core `ISpStream` wrapper over an underlying `IStream`.
- **Important symbols:** `struct spstream`; `SetBaseStream/GetBaseStream/GetFormat/Close`; forwards most `IStream` ops.
- **Dependencies:** COM `IStream`, SAPI stream error codes (`SPERR_*`), optional `WAVEFORMATEX` storage.
- **Integration role:** Implements `CLSID_SpStream`; used as generalized speech stream adapter.
- **Risks:** `Clone` and `BindToFile` unimplemented; closed/uninitialized state handling is strict and may surprise clients.
- **Study notes:** Compare behavior to native SAPI for edge cases (`Close` semantics, format ownership).

## `sources/gaming/wine/dlls/sapi/token.c`
- **Purpose:** Large token/registry subsystem: data keys, token categories, token enum builder, object tokens, automation bridges.
- **Important symbols:** `data_key_*`, `token_category_*`, `token_enum_*`, `token_*`, `speech_token_*`; helper `score_attributes`; token instantiation via `token_CreateInstance`.
- **Dependencies:** Win32 registry APIs, COM activation, dispatch typeinfo cache.
- **Integration role:** Backbone of SAPI token discovery/defaulting/attribute filtering for voices/audio and engine creation.
- **Risks:** Extensive partial implementation (`E_NOTIMPL` in many methods), attribute parsing capped at 64 clauses, several TODO/FIXME paths (default category loading, HKCU precedence).
- **Study notes:** Focus on end-to-end path: category `SetId` → `EnumTokens` → token `CreateInstance`; this is critical to `SpVoice` startup.

## `sources/gaming/wine/dlls/sapi/tts.c`
- **Purpose:** Main speech synthesis orchestration implementing `ISpeechVoice`, `ISpVoice`, and engine site (`ISpTTSEngineSite`).
- **Important symbols:** `struct speech_voice`; `spvoice_SetOutput/SetVoice/Speak/WaitUntilDone`; async `speak_task`; format negotiation `set_output_format`; resampling via `IMFTransform` (`CResamplerMediaObject`).
- **Dependencies:** SAPI engine interfaces (`ISpTTSEngine`), token subsystem, async queue, Media Foundation (`mfplat`, `wmcodecdsp`), output stream/audio interfaces.
- **Integration role:** High-level API entry for TTS; ties text parsing (`xml.c`), engine token activation (`token.c`), and audio rendering (`stream.c`/`mmaudio.c`).
- **Risks:** Many event/notification/automation methods stubbed; purge/abort behavior relies on queue + audio state transitions; resampler/media-type negotiation failures can hard-fail speech.
- **Study notes:** Validate synchronous vs async speak completion signaling and abort semantics under concurrent calls.

## `sources/gaming/wine/dlls/sapi/xml.c`
- **Purpose:** SSML parser converting XML input into `SPVTEXTFRAG` chains and updated `SPVSTATE`.
- **Important symbols:** parser structs (`xml_parser`, `xml_elem`, `xml_attr`); `parse_sapi_xml`; SSML handlers `parse_ssml_speak_elem`, `parse_ssml_elems`, `parse_ssml_prosody_elem`.
- **Dependencies:** SAPI voice state types, locale conversion (`LocaleNameToLCID`), math transforms (`log`, `log2`) for prosody scaling.
- **Integration role:** Used by `spvoice_Speak` when XML/auto-detected XML is provided; drives per-fragment voice parameters.
- **Risks:** Strict parser with limited element support (`p`, `s`, `prosody` only); unknown attributes/elements often return `E_NOTIMPL`/format error; namespace stack capped at 64.
- **Study notes:** Good target for compatibility expansion: SAPI XML mode currently `E_NOTIMPL`, SSML coverage intentionally narrow.

