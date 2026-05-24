# Research: sources/gaming/wine/dlls/dmsynth/dmsynth_private.h

Source group: `group-018765-04bbea262571`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dmsynth/Makefile.in`
- Purpose: Build definition for `dmsynth.dll` (Wine DirectMusic software synthesizer module).
- Important symbols/config:
  - `MODULE = dmsynth.dll`
  - `IMPORTS` includes FluidSynth PE libs plus COM/Win32 deps (`dxguid`, `uuid`, `ole32`, `advapi32`, `user32`).
  - `PARENTSRC = ../dmusic` ties it into the broader DirectMusic tree.
  - `SOURCES` compiles `dmsynth.idl`, `dmsynth_main.c`, `synth.c`, `synthsink.c`.
- Dependencies: Build-time FluidSynth headers/libs via `$(FLUIDSYNTH_PE_CFLAGS)` and `$(FLUIDSYNTH_PE_LIBS)`.
- Integration role: Entry point wiring for COM classes + synth engine + sink backend in one DLL.
- Risks: Build success and runtime behavior depend heavily on FluidSynth ABI availability/configuration.

## `sources/gaming/wine/dlls/dmsynth/dmsynth.idl`
- Purpose: Declares COM coclasses exposed by the DLL.
- Important symbols/config:
  - `DirectMusicSynth` with CLSID `58c2b4d0-46e7-11d1-89ac-00a0c9054129`, interface `IDirectMusicSynth`.
  - `DirectMusicSynthSink` with CLSID `aec17ce3-a514-11d1-afa6-00aa0024d8b6`, interface `IDirectMusicSynthSink`.
  - Threading model `both`, plus ProgID/version-independent ProgID metadata.
- Dependencies: COM registration/activation path and `dmusic` interface definitions.
- Integration role: Source of class metadata used by registration and class factory lookup.
- Risks: Any CLSID/ProgID mismatch breaks COM activation compatibility.

## `sources/gaming/wine/dlls/dmsynth/dmsynth.spec`
- Purpose: Exports private COM server entry points.
- Important symbols/config:
  - `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` marked `-private`.
- Dependencies: Wine loader/export mechanism and implementation in module sources.
- Integration role: Enables COM class factory access and registration lifecycle.
- Risks: Export signature drift would break activation/registration at runtime.

## `sources/gaming/wine/dlls/dmsynth/dmsynth_main.c`
- Purpose: COM DLL front door and class factory implementation; GUID debug helper.
- Important symbols/config:
  - `IClassFactoryImpl` binds vtable + `create_instance` callback.
  - Static factories: `Synth_CF` -> `synth_create`, `SynthSink_CF` -> `synth_sink_create`.
  - `DllGetClassObject` routes CLSIDs `CLSID_DirectMusicSynth` / `CLSID_DirectMusicSynthSink`.
  - `debugstr_dmguid()` maps many DirectMusic CLSIDs/IIDs/GUIDs for logging.
- Dependencies: `dmsynth_private.h`, COM runtime, DirectMusic GUID sets, Wine debug infra.
- Integration role: Connects COM activation to actual synth/sink objects defined in `synth.c` and `synthsink.c`.
- Risks:
  - Factory `AddRef/Release` are fixed non-heap counters (intentional), but unusual semantics can confuse diagnostics.
  - `DllGetClassObject` only serves `IID_IClassFactory`; no fallback for `IUnknown` requests.

## `sources/gaming/wine/dlls/dmsynth/dmsynth_private.h`
- Purpose: Shared internal header for synth/sink implementation.
- Important symbols/config:
  - Declares constructors: `synth_create`, `synth_sink_create`.
  - Utility structs/macros: `flag_info`, `guid_info`, `FE`, `GE`.
  - Declares `debugstr_dmguid`.
  - Pulls in DirectMusic/KS headers (`dmusici.h`, `dmusicf.h`, `dmusics.h`, `dmksctrl.h`).
- Dependencies: Win32 base headers, Wine debug/list utilities, DirectMusic/KS APIs.
- Integration role: Common contract between `dmsynth_main.c`, `synth.c`, `synthsink.c`.
- Risks: Broad include surface increases coupling; changes here ripple across all module sources.

## `sources/gaming/wine/dlls/dmsynth/synth.c`
- Purpose: Core `IDirectMusicSynth8` implementation backed by FluidSynth, including DLS download, MIDI event scheduling, render path, and `IKsControl` properties.
- Important symbols/config:
  - Core object: `struct synth` with COM interfaces, state flags, lock, lists (`instruments`, `waves`, `events`, `voices`, `presets`), FluidSynth handles.
  - Lifecycle/API: `synth_Open`, `synth_Close`, `synth_Download`, `synth_Unload`, `synth_PlayBuffer`, `synth_Render`, `synth_SetSynthSink`, `synth_Activate`.
  - DLS handling: `synth_download_wave`, `synth_download_instrument`, articulation parsing (`CONNECTIONLIST` -> FluidSynth generators/modulators).
  - Default modulation map: `set_default_voice_connections()` encodes DLS-like behavior (LFO/EG/filter/gain/pitch/pan/reverb/chorus).
  - KS properties: supports `GUID_DMUS_PROP_*` queries and volume set via `IKsControl::KsProperty`.
- Dependencies: FluidSynth API, DirectMusic event/download structures, Wine list/thread/debug helpers, math (`pow`, `log2`).
- Integration role: Main synthesis engine consumed by sink render thread; receives timing from sink (`RefTimeToSample`) and outputs PCM in `Render`.
- Risks:
  - Many partially implemented paths (`FIXME`/stubs): `PlayVoice`, `StopVoice`, `GetVoiceState`, `Refresh`, some download/articulation types.
  - Error collapsing in `synth_download_instrument`: non-OOM failures can return `E_OUTOFMEMORY` via shared `goto error`.
  - Subtle MIDI defaults/comments suggest possible spec deviations (e.g., noted FluidSynth behavioral mismatches).
  - Concurrency complexity around event/voice/wave lists; relies on disciplined `CRITICAL_SECTION` usage.
  - Minor logging typo in `synth_Download` trace uses `free` symbol instead of `ret_free`.

## `sources/gaming/wine/dlls/dmsynth/synthsink.c`
- Purpose: `IDirectMusicSynthSink` implementation connecting synth output to DirectSound with timing/render worker threads; also exposes latency clock.
- Important symbols/config:
  - Core object: `struct synth_sink` with sink + `IKsControl` + `IReferenceClock` interfaces, master clock, dsound/buffer, thread handles/events, latency/play/write tracking.
  - Activation flow: `synth_sink_activate()` creates/uses DS buffer, starts timing and render threads.
  - Thread funcs:
    - `synth_sink_timing_thread`: tracks play/write cursor + timestamp via notifications.
    - `synth_sink_render_thread`: periodic render (`WRITE_PERIOD` ms), write pacing, underrun handling.
  - Format/timing conversion: `SampleToRefTime`, `RefTimeToSample`, desired buffer sizing.
  - KS property support: only `GUID_DMUS_PROP_SinkUsesDSound` GET.
- Dependencies: DirectSound, DirectMusic synth interface, master `IReferenceClock`, Win32 threading/sync primitives.
- Integration role: Runtime bridge from synth-generated PCM to actual audio playback and latency reporting.
- Risks:
  - Intentional no-ref ownership of `synth` avoids cycle but makes lifecycle coupling fragile if caller violates destroy order.
  - Thread startup uses stack parameter structs passed to `CreateThread`; synchronized via `started_event`, but correctness depends on that handshake always completing.
  - Several methods are semi-stub/stub (`Activate` logs semi-stub; KS method/event, clock advise methods not implemented).
  - Timing/underrun compensation is heuristic; edge cases can produce jitter/latency drift.

## Study Notes
- Module split is clean: `dmsynth_main.c` (COM factory), `synth.c` (engine), `synthsink.c` (output/timing).
- Primary compatibility layer is DLS-to-FluidSynth translation (`CONNECTION` mapping, default mod graph, wave/instrument download semantics).
- For deeper research, focus next on:
  - Event scheduling correctness between `PlayBuffer` and `Render`.
  - Lifetime/threading invariants between synth and sink during activate/deactivate/destruction.
  - Gaps from `FIXME` markers that impact real DirectMusic titles.

