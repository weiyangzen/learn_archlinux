# Research: sources/gaming/wine/libs/faudio/src/FAPOFX_masteringlimiter.c

Source group: `group-020041-af71e0994259`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/faudio/src/F3DAudio.c`
- **Purpose:** Core X3DAudio-compatible 3D math/validation engine: initializes `F3DAUDIO_HANDLE`, validates listener/emitter/DSP inputs, computes matrix coefficients, LPF/reverb distance terms, doppler, and emitter angle.
- **Important symbols/config:** `F3DAudioInitialize8`, `F3DAudioCheckInitParams`, `F3DAudioCheckCalculateParams`, `F3DAudioCalculate`; handle layout macros (`SPEAKERMASK`, `SPEAKERCOUNT`, etc.); speaker topology tables (`ConfigInfo`, `SpeakerInfo`); diffusion/cone/distance helpers.
- **Dependencies:** `F3DAudio.h`, `FAudio_internal.h`, math wrappers (`FAudio_*`), speaker mask constants, DSP flag constants.
- **Integration role:** Numerical backend used directly by clients and by FACT wrapper (`FACT3D.c`) to drive per-voice output matrices and 3D variables.
- **Risks/limitations:** Many behaviors are reverse-engineered with tuned constants (`*_TOLERANCE`, `*_MINIMUM_INNER_RADIUS`) and noted as approximate; several TODOs (`InnerRadiusAngle`, high-accuracy cone/diffusion, delay); parameter checks rely on `FAudio_assert` macro style; float equality/edge handling can be brittle near singularities.
- **Study notes:** Speaker azimuth mappings intentionally differ from header-declared masks for emulation accuracy; mono vs multi-channel emitter paths differ substantially; LFE redirection and center-skip logic are flag-driven and easy to regress.

### `sources/gaming/wine/libs/faudio/src/FACT.c`
- **Purpose:** Public FACT/XACT runtime implementation for engine, sound bank, wave bank, wave, and cue lifecycle/control APIs.
- **Important symbols/config:** `FACTCreateEngine*`, `FACTAudioEngine_Initialize/ShutDown/DoWork`, notification helpers (`send_*_notification`), `FACTSoundBank_*`, `FACTWaveBank_*`, `FACTWave_*`, `FACTCue_*`.
- **Dependencies:** `FAudioFX.h`, `FACT_internal.h`, FAudio voice APIs, parser/internal helpers from `FACT_internal.c`, global `apiLock/sbLock/wbLock`.
- **Integration role:** Main orchestration layer bridging parsed XACT assets and live FAudio voices, threading, notifications, category/variable control, and 3D application.
- **Risks/limitations:** Several APIs are TODO stubs (`PrepareWave` variants, cue output routing); notification registration realloc appears to size using `sizeof(FACTNotification)` while storing `FACTNotificationDescription`; heavy lock nesting/cross-calls may depend on mutex recursion semantics; many destroy paths are synchronous and lock-heavy.
- **Study notes:** Engine creates a background API thread and also expects `DoWork`; reverb submix created when DSP presets exist; managed cue cleanup behavior differs from explicit cue ownership.

### `sources/gaming/wine/libs/faudio/src/FACT3D.c`
- **Purpose:** Thin FACT-to-F3DAudio adapter for init/calc/apply.
- **Important symbols/config:** `FACT3DInitialize`, `FACT3DCalculate`, `FACT3DApply`; default unity distance curve; auto channel-azimuth fallback (`aStereoLayout`, `a5Point1Layout`, etc.).
- **Dependencies:** `FACT3D.h`, FACT global variables (`SpeedOfSound`), F3DAudio APIs.
- **Integration role:** Converts FACT runtime state into F3DAudio calls and writes calculated matrix/distance/doppler/orientation back onto cue variables.
- **Risks/limitations:** Mutates `pEmitter` in-place (assigns curves/azimuth arrays); narrow channel-count support for auto-azimuth setup; returns `0` on invalid inputs rather than rich error codes.
- **Study notes:** Always requests matrix+doppler+emitter-angle flags in one call; orientation angle converted radians→degrees before writing `"OrientationAngle"` variable.

### `sources/gaming/wine/libs/faudio/src/FACT_internal.c`
- **Purpose:** Internal runtime core: file I/O abstraction, sound/cue update loop, RPC evaluation, event triggering, streaming callbacks, and XACT binary parsers (`XGS`, `SDBK`, `WAVEBANK`).
- **Important symbols/config:** `FACT_INTERNAL_GetNextWave`, `create_sound`, `play_sound`, `FACT_INTERNAL_UpdateSound`, `FACT_INTERNAL_APIThread`, `FACT_INTERNAL_ParseAudioEngine/SoundBank/WaveBank`; version gates (`FACT_CONTENT_VERSION_*`, `WAVEBANK_HEADER_VERSION_*`).
- **Dependencies:** `FACT_internal.h`, `FAudioFX.h`, `stb_frand`, FAudio platform/thread/voice APIs.
- **Integration role:** Implements most nontrivial behavior invoked by `FACT.c` public APIs (parsing, scheduling, variation logic, fades/RPCs, stream refill).
- **Risks/limitations:** Many `FIXME/TODO` branches and inferred format behavior; parsing is pointer/arithmetic heavy with limited explicit bounds guards; logic relies on exact format quirks and bitfields; real-time path mixes state mutation with callback-driven streaming.
- **Study notes:** Instance limiting policies and interactive variation switching are central behavior points; API thread targets ~10ms cadence; filter frequency conversion compensates for internal filter coefficient expectations.

### `sources/gaming/wine/libs/faudio/src/FACT_internal.h`
- **Purpose:** Shared internal schema for FACT runtime objects, parsed asset structures, runtime instances, enums/flags, and internal function prototypes.
- **Important symbols/config:** accessibility flags, max-instance behavior enum, event/variation/RPC/DSP structs, runtime structs (`FACTAudioEngine`, `FACTSoundBank`, `FACTWaveBank`, `FACTWave`, `FACTCue`), function declarations for parser/update/callback paths.
- **Dependencies:** `FACT.h`, `FACT3D.h`, `FAudio_internal.h`.
- **Integration role:** ABI contract between `FACT.c`, `FACT_internal.c`, and related modules.
- **Risks/limitations:** Large mutable structs shared broadly increase coupling; fixed 3D matrix storage on cue (`2 * 8`) hard-limits assumptions (stereo source max in active 3D path).
- **Study notes:** Reading this header first is the fastest way to map ownership/lifetime and understand how parsed data becomes runtime playback state.

### `sources/gaming/wine/libs/faudio/src/FAPOBase.c`
- **Purpose:** Base implementation for FAPO effect objects: vtable setup, reference counting, format checks, lock-for-process checks, parameter-block handling, and simple passthrough mixing helper.
- **Important symbols/config:** `CreateFAPOBase*`, `FAPOBase_LockForProcess`, `FAPOBase_SetParameters/GetParameters`, `FAPOBase_BeginProcess/EndProcess`, `FAPOBase_ProcessThru`.
- **Dependencies:** `FAPOBase.h`, `FAudio_internal.h`.
- **Integration role:** Common scaffolding used by specific FAPOFX effects (`EQ`, `Echo`, `MasteringLimiter`, `Reverb` implementations elsewhere).
- **Risks/limitations:** Several fields marked FIXME/unimplemented; parameter triple-buffer sequencing is explicitly suspected as imperfect by comment; passthrough mix loops are naive and not channel-matrix aware.
- **Study notes:** Good reference for required FAPO method wiring and allocator injection pattern.

### `sources/gaming/wine/libs/faudio/src/FAPOFX.c`
- **Purpose:** Effect factory/router from CLSID to concrete FAPOFX constructor.
- **Important symbols/config:** `FAPOFX_CreateFX*`, `CHECK_AND_RETURN` macro, GUID matching for normal/legacy class IDs.
- **Dependencies:** `FAPOFX.h`, `FAudio_internal.h`, per-effect creators (`FAPOFXCreateEQ`, `...Reverb`, etc.).
- **Integration role:** Entry point clients use to instantiate built-in effects.
- **Risks/limitations:** Unknown CLSID returns generic `-1`; dispatch relies on exact GUID binary match.
- **Study notes:** Legacy GUID path is first-class and toggles constructor `legacy` mode per effect.

### `sources/gaming/wine/libs/faudio/src/FAPOFX_echo.c`
- **Purpose:** Echo effect class shell (registration + construction + parameter plumbing).
- **Important symbols/config:** `FAPOFX_CLSID_FXEcho` and legacy CLSID, `FAPOFXCreateEcho`, `FAPOFXEcho_Initialize`, `FAPOFXEcho_Process`.
- **Dependencies:** `FAPOFX.h`, `FAudio_internal.h`, `FAPOBase`.
- **Integration role:** Instantiable effect object with proper COM-like lifetime and parameter blocks, but DSP core is not implemented.
- **Risks/limitations:** `Process` is TODO (no actual echo processing); init mostly copies parameter blocks without deep validation.
- **Study notes:** Pattern mirrors other effects: allocate object + 3 parameter blocks, set vtable overrides, wire destructor.

### `sources/gaming/wine/libs/faudio/src/FAPOFX_eq.c`
- **Purpose:** EQ effect class shell analogous to Echo.
- **Important symbols/config:** `FAPOFX_CLSID_FXEQ` (+legacy), `FAPOFXCreateEQ`, default `FAPOFXEQParameters`, init/process/destructor hooks.
- **Dependencies:** `FAPOFX.h`, `FAudio_internal.h`, `FAPOBase`.
- **Integration role:** Provides effect instantiation and parameter transport for EQ; DSP algorithm itself pending.
- **Risks/limitations:** `Process` is TODO; behavior currently largely no-op beyond framework mechanics.
- **Study notes:** Useful as template for how parameter structs and registration metadata are bound into a FAPO implementation.

### `sources/gaming/wine/libs/faudio/src/FAPOFX_masteringlimiter.c`
- **Purpose:** Mastering limiter effect class shell (registration/creation scaffolding).
- **Important symbols/config:** `FAPOFX_CLSID_FXMasteringLimiter` (+legacy), `FAPOFXCreateMasteringLimiter`, default limiter params, basic init/process/destructor.
- **Dependencies:** `FAPOFX.h`, `FAudio_internal.h`, `FAPOBase`.
- **Integration role:** Enables object creation and parameter API compatibility for limiter effect in engine pipelines.
- **Risks/limitations:** Actual limiter DSP is TODO; current processing path does not apply limiting.
- **Study notes:** Same construction idiom as EQ/Echo; codebase signals that factory coverage exists before full DSP implementation parity.

