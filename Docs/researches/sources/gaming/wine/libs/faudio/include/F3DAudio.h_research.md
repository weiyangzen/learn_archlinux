# Research: sources/gaming/wine/libs/faudio/include/F3DAudio.h

Source group: `group-020040-597063c6ea8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/faudio/include/F3DAudio.h`
- **Purpose:** C API surface for X3DAudio-compatible 3D spatialization inputs/outputs used by FAudio/FACT.
- **Important symbols/config:** `F3DAUDIO_HANDLE` (20-byte opaque state), listener/emitter/cone/curve structs, `F3DAudioInitialize`, `F3DAudioCalculate`, flag bitmask (`F3DAUDIO_CALCULATE_*`) controlling which DSP outputs are computed.
- **Dependencies:** Only `<stdint.h>`; redefines Windows speaker-position/channel-mask constants when absent.
- **Integration role:** Produces matrix/delay/doppler/reverb coefficients consumed by voice/cue APIs (notably FACT3D + cue matrix application).
- **Risks:** Heavy ABI sensitivity from `#pragma pack(push, 1)` and pointer-bearing structs (`pMatrixCoefficients`, curves); caller must provision correct buffer sizes for channel matrix/delay arrays; channel-mask mismatches can produce wrong routing.
- **Study notes:** Map each `F3DAUDIO_CALCULATE_*` flag to required `F3DAUDIO_DSP_SETTINGS` fields; verify expected matrix dimensions = `SrcChannelCount * DstChannelCount`.

### FILE: `sources/gaming/wine/libs/faudio/include/FACT.h`
- **Purpose:** Full XACT-compatible runtime interface on top of FAudio (engine, sound bank, wave bank, cue, wave, notifications, globals).
- **Important symbols/config:** `FACTRuntimeParameters` (engine bootstrap), wavebank on-disk structs (`FACTWaveBankHeader/Data/Entry`), notification type constants, state flags (`FACT_STATE_*`), content version (`FACT_CONTENT_VERSION 46`), major API families `FACTAudioEngine_*`, `FACTSoundBank_*`, `FACTWaveBank_*`, `FACTCue_*`, `FACTWave_*`.
- **Dependencies:** Includes `FAudio.h`; forward-declares `F3DAUDIO_DSP_SETTINGS` for `FACTSoundBank_Play3D`.
- **Integration role:** High-level content-driven audio system consuming authored XACT assets, driving FAudio voices and optional 3D calculations.
- **Risks:** Explicit ABI caveats in comments (`FACTRuntimeParameters` packing bug, `PrepareStreamingWave` `pbWaveData` ABI bug); multiple packed structs and bitfields imply compiler/endianness/layout fragility; callbacks and async I/O contracts must match expected calling convention.
- **Study notes:** Trace init path (`FACTCreateEngine` -> `FACTAudioEngine_Initialize` -> bank creation -> cue/wave playback); document which flags are runtime-only vs serialized-file metadata.

### FILE: `sources/gaming/wine/libs/faudio/include/FACT3D.h`
- **Purpose:** Bridge layer connecting FACT cue playback to F3DAudio spatial calculations.
- **Important symbols/config:** Azimuth constants/layout arrays (`aStereoLayout`, `a5Point1Layout`, etc.), `FACT3DInitialize`, `FACT3DCalculate`, `FACT3DApply`.
- **Dependencies:** Includes both `F3DAudio.h` and `FACT.h`.
- **Integration role:** Takes listener/emitter state, computes DSP settings, then applies matrix/effect outputs to a `FACTCue`.
- **Risks:** Layout arrays assume channel ordering conventions; wrong channel count/layout pairing can mis-pan; `FACT3DCalculate` mutates emitter/DSP settings so caller ownership/lifetime matters.
- **Study notes:** Confirm where these static layout arrays are selected from speaker mask in implementation; validate `FACT3DApply` maps all relevant DSP fields (not just matrix).

### FILE: `sources/gaming/wine/libs/faudio/include/FAPO.h`
- **Purpose:** C-structured equivalent of XAPO effect interface (vtable-like function-pointer contract).
- **Important symbols/config:** `FAPO` struct function table (`Initialize`, `LockForProcess`, `Process`, `Set/GetParameters`, etc.), registration/format/process buffer structs, capability flags (`FAPO_FLAG_*`), frame/channel bounds.
- **Dependencies:** Includes `FAudio.h` types (`FAudioGUID`, format structs, calling macros).
- **Integration role:** Effect plug-in ABI used in `FAudioEffectChain` for source/submix/master voices.
- **Risks:** Implementers must satisfy strict lifetime/thread/process-lock semantics manually; incorrect `Process` buffer flags/frame counts can corrupt audio graph behavior; always-present Set/GetParameters pointers may tempt unsafe no-op implementations.
- **Study notes:** Build a checklist for custom FAPO implementers: format negotiation, lock/unlock invariants, realtime-safe `Process`, parameter synchronization.

### FILE: `sources/gaming/wine/libs/faudio/include/FAPOBase.h`
- **Purpose:** Helper base implementation for building FAPOs (reference counting, format validation, parameter block swapping, passthrough mixing utilities).
- **Important symbols/config:** `FAPOBase` struct (public vtable + internal state), `CreateFAPOBase*`, `FAPOBase_ValidateFormat*`, `FAPOBase_ProcessThru`, parameter lifecycle APIs (`BeginProcess/EndProcess`, `ParametersChanged`).
- **Dependencies:** Includes `FAPO.h`; uses allocator callback types from `FAudio.h`.
- **Integration role:** Shared scaffold for custom effects and built-in effects, reducing repeated XAPO boilerplate.
- **Risks:** Internal fields are exposed in header (not opaque), so external misuse can break invariants; packing at 8 and mixed public/private fields increase ABI-coupling risk across compilers; destructor wiring is mandatory for safe cleanup.
- **Study notes:** Follow the provided initialization pattern in comments closely; inspect implementation to understand producer/consumer parameter block model (`m_pParameterBlocks`, `m_fProducer`).

### FILE: `sources/gaming/wine/libs/faudio/include/FAPOFX.h`
- **Purpose:** Factory/API definitions for prebuilt XAPOFX-style effects (EQ, limiter, reverb, echo).
- **Important symbols/config:** CLSID constants (including legacy GUID variants), parameter structs (`FAPOFXEQParameters`, etc.), parameter min/max/default constants, `FAPOFX_CreateFX*`.
- **Dependencies:** Includes `FAPO.h`.
- **Integration role:** Lets callers instantiate common effects as `FAPO*` objects for `FAudioEffectChain`.
- **Risks:** Parameter units are partly underspecified (comment notes loudness ambiguity); passing wrong `InitDataByteSize` or CLSID/parameter mismatch can fail or misconfigure effect startup.
- **Study notes:** Cross-reference each CLSID with expected parameter struct and bounds before runtime parameter updates; legacy GUID support matters for XAudio 2.7-era compatibility.

### FILE: `sources/gaming/wine/libs/faudio/include/FAudio.h`
- **Purpose:** Core FAudio public API: engine lifecycle, device enumeration, voice graph creation/control, buffers, callbacks, effect chains, allocators, and I/O helpers.
- **Important symbols/config:** Major opaque handles (`FAudio`, `FAudioVoice*`), format structs, buffer structs, constants/error codes, voice flags (`FAUDIO_VOICE_*`), engine functions (`FAudioCreate`, `FAudio_StartEngine`), voice APIs (`FAudioVoice_*`, `FAudioSourceVoice_*`), callback interfaces, version macros (`FAUDIO_MAJOR_VERSION 26`, `FAUDIO_TARGET_VERSION 8`).
- **Dependencies:** Standard C headers only; defines common macros/calling conventions and shares speaker-mask constants with F3DAudio.
- **Integration role:** Foundation layer consumed by FACT, F3DAudio, FAPO/FX modules and by external applications.
- **Risks:** Real-time constraints + callback threading expectations are implicit; many APIs require strict channel/sample-rate/matrix size consistency; several functions are marked discouraged/deprecated (e.g., `FAudio_CommitChanges`, `CreateMasteringVoice8` comment).
- **Study notes:** Understand operation-set batching (`CommitOperationSet`) and voice routing model first; map which APIs are hard realtime paths vs setup/control paths.

### FILE: `sources/gaming/wine/libs/faudio/include/FAudioFX.h`
- **Purpose:** XAudio2FX-style built-in effect definitions (volume meter, reverb, collector) and reverb parameter conversion helpers.
- **Important symbols/config:** Effect CLSIDs, reverb parameter structs (`FAudioFXReverbParameters`, `...9`, `...I3DL2`), extensive min/max/default constants, many `FAUDIOFX_I3DL2_PRESET_*` macros, creators (`FAudioCreateVolumeMeter`, `FAudioCreateReverb*`), conversion funcs (`ReverbConvertI3DL2ToNative*`).
- **Dependencies:** Includes `FAudio.h`; effects are exposed as `FAPO**` outputs.
- **Integration role:** Supplies drop-in stock effects for voice effect chains and compatibility with XAudio2 reverb workflows.
- **Risks:** Header explicitly notes lack of support for XAudio 2.9 “new” 7.1 reverb parameter behavior; dual parameter struct variants (`Parameters` vs `Parameters9`) can be confused; wide constant surface encourages out-of-range user input if not validated.
- **Study notes:** Treat I3DL2 presets as canonical tuning seeds, then convert to native structs; verify which reverb creator (`Reverb` vs `Reverb9`) aligns with target channel topology.

