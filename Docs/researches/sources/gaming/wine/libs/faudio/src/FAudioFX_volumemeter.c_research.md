# Research: sources/gaming/wine/libs/faudio/src/FAudioFX_volumemeter.c

Source group: `group-020042-b9d12d42bf14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/faudio/src/FAPOFX_reverb.c`

- **Purpose**: Skeleton/stub implementation of XAPOFX-style `FXReverb` FAPO wrapper (including legacy CLSID variant), not a real DSP reverb.
- **Important symbols/config**:
  - `FAPOFX_CLSID_FXReverb`, `FAPOFX_CLSID_FXReverb_LEGACY`
  - `FXReverbProperties` / `_LEGACY` with strict in-place flags (`INPLACE_SUPPORTED | INPLACE_REQUIRED`)
  - `FAPOFXReverb_Initialize`: copies initial params into triple parameter blocks
  - `FAPOFXReverb_Process`: currently `/* TODO */`
  - `FAPOFXCreateReverb`: allocates object/param blocks, sets vtable and destructor
- **Dependencies**:
  - `FAPOFX.h`, `FAudio_internal.h`, `FAPOBase` allocator/bootstrap helpers.
- **Integration role**:
  - Exposes a creatable FAPO node for effect chains, with legacy/non-legacy identity handling.
- **Risks**:
  - Processing path is unimplemented; behavior is effectively placeholder.
  - Heavy reliance on asserts for parameter size validity.
- **Study notes**:
  - Compare with fully implemented `FAudioFX_reverb.c` to understand expected FAPO lifecycle and DSP processing pattern.

---

## `sources/gaming/wine/libs/faudio/src/FAudio.c`

- **Purpose**: Main public engine/voice API surface for construction, voice graph management, routing, effect chains, filters, buffers, and lifecycle.
- **Important symbols/config**:
  - Engine lifecycle: `FAudioCreate`, `FAudio_Initialize`, `FAudio_StartEngine`, `FAudio_StopEngine`, `FAudio_Release`
  - Voice creation: `FAudio_CreateSourceVoice`, `FAudio_CreateSubmixVoice`, `FAudio_CreateMasteringVoice(8)`
  - Routing/mixing controls: `FAudioVoice_SetOutputVoices`, `SetOutputMatrix`, `SetVolume`, `SetChannelVolumes`
  - FX management: `FAudioVoice_SetEffectChain`, `Set/GetEffectParameters`, `Enable/DisableEffect`
  - Buffering/playback: source start/stop/submit/flush/loop/state/sample-rate updates
  - Debug env toggles via `FAudio_SetDebugConfiguration` (`FAUDIO_LOG_*`)
- **Dependencies**:
  - Internal pipeline (`FAudio_internal.*`) for decode/resample/mix/effects, platform backend, linked-list helpers, optional WMA decoder.
- **Integration role**:
  - Owns the authoritative audio graph state and synchronization primitives used by `FAudio_INTERNAL_UpdateEngine`.
- **Risks**:
  - Several `FIXME/TODO` areas (notably destructive `SetEffectChain` validation flow).
  - Lock-heavy code paths and callback unlock/relock sequences are correctness-sensitive.
  - Some compatibility hacks (`CreateMasteringVoice8` device-id parsing, ignored `StreamCategory`).
- **Study notes**:
  - Trace: `Create*Voice` -> `SetOutputVoices/SetEffectChain` -> `FAudio_INTERNAL_GenerateOutput`.
  - Pay attention to version-dependent behavior (`audio->version > 7` checks).

---

## `sources/gaming/wine/libs/faudio/src/FAudioFX_reverb.c`

- **Purpose**: Full native reverb DSP effect and FAPO implementation (XAudio2FX-style), including v7/v9 parameter models and I3DL2 conversion.
- **Important symbols/config**:
  - DSP blocks: `DspDelay`, `DspBiQuad`, `DspCombShelving`, `DspAllPass`, `DspReverb`
  - Network tuning constants: `COMB_DELAYS`, `APF_IN_DELAYS`, `APF_OUT_DELAYS`
  - Format guards: `IsFloatFormat`, `IsInput/OutputFormatSupported`, `LockForProcess`
  - Runtime: `FAudioFXReverb_Process`, per-topology processors (`1->1`, `2->2`, `1/2/5.1 -> 5.1`)
  - APIs: `FAudioCreateReverb*`, `FAudioCreateReverb9*`, `ReverbConvertI3DL2ToNative*`
- **Dependencies**:
  - `FAudioFX.h`, `FAudio_internal.h`, FAPO base contract, allocator callbacks, math wrappers.
- **Integration role**:
  - Drop-in effect-chain processor on source/submix/master voices with tail behavior via `FAPO_BUFFER_SILENT`.
- **Risks**:
  - Feature gaps noted in code (`RoomSize`/`Density` not meaningfully used; 7.1-related params only partially represented).
  - Silence detection threshold (`total < 1e-7`) may be brittle for long tails/noise floors.
  - Channel support intentionally constrained (1/2/6).
- **Study notes**:
  - Good reference implementation for how FAPO locking, parameter updates, bypass copy, and tail semantics are expected to work.

---

## `sources/gaming/wine/libs/faudio/src/FAudioFX_volumemeter.c`

- **Purpose**: Volume meter FAPO calculating per-channel peak and RMS.
- **Important symbols/config**:
  - `FAudioFX_CLSID_AudioVolumeMeter`
  - `VolumeMeterProperties`: channel/rate/bit-depth/buffer-count must match, in-place required
  - `LockForProcess`: validates formats and allocates contiguous peak/RMS storage for triple parameter blocks
  - `Process`: per-channel peak + RMS over `ValidFrameCount`
  - `GetParameters`: returns latest measured values
- **Dependencies**:
  - `FAudioFX.h`, `FAudio_internal.h`, FAPO base alloc/process lifecycle.
- **Integration role**:
  - Analysis/monitoring effect in chains, no intentional signal transformation logic.
- **Risks**:
  - No explicit handling for `ValidFrameCount == 0` before RMS division.
  - Relies on lock/unlock lifecycle for allocation/free symmetry.
- **Study notes**:
  - Useful minimal example of FAPO parameter-buffer usage and custom `GetParameters`.

---

## `sources/gaming/wine/libs/faudio/src/FAudio_internal.c`

- **Purpose**: Core runtime engine implementation: graph traversal, decoding, resampling, filtering, effect-chain execution, and final mix generation.
- **Important symbols/config**:
  - Engine tick: `FAudio_INTERNAL_UpdateEngine` -> `FAudio_INTERNAL_GenerateOutput`
  - Voice mixing: `FAudio_INTERNAL_MixSource`, `FAudio_INTERNAL_MixSubmix`
  - Buffer decode loop: `FAudio_INTERNAL_DecodeBuffers`, bytes-needed helper
  - FX pipeline: `FAudio_INTERNAL_ProcessEffectChain`, effect-chain cache growth helpers
  - Filtering: `FAudio_INTERNAL_FilterVoice` (state-variable filter)
  - Codec decoders: PCM (8/16/24/32/32F), MSADPCM mono/stereo, WMA error fallback
  - List/sort helpers and debug logging backend
- **Dependencies**:
  - Internal structs/macros from `FAudio_internal.h`, platform mutex/threading API, operation-set queueing, optional WMA backend.
- **Integration role**:
  - Execution core called by platform audio callback path; all public API state changes converge here.
- **Risks**:
  - Multiple explicit hack/fixme comments around decode padding/buffer edges indicate fragile zones.
  - Complex lock choreography around callbacks can be race/deadlock-sensitive if modified.
  - Uses asserts for invariants that may hard-fail in debug builds.
- **Study notes**:
  - For behavior debugging, start at `FAudio_INTERNAL_GenerateOutput` and follow source->submix->master flow.

---

## `sources/gaming/wine/libs/faudio/src/FAudio_internal.h`

- **Purpose**: Internal platform abstraction + core type/macro/prototype contract shared across FAudio implementation files.
- **Important symbols/config**:
  - Platform macro layers (`FAUDIO_WIN32_PLATFORM`, `FAUDIO_SDL3_PLATFORM`) for memory/math/string/log/endian ops
  - Core structs: `FAudio`, `FAudioVoice`, `LinkedList`, `FAudioBufferEntry`
  - Internal callbacks/types: decode/resample/mix/filter state
  - Operation set API declarations and debug macro system (`LOG_*`)
  - Fixed-point resampling constants/macros (`FIXED_PRECISION`, `DOUBLE_TO_FIXED`, etc.)
  - Helper: `WriteWaveFormatExtensible`, speaker mask mapping
- **Dependencies**:
  - Public headers (`FAudio.h`, `FAPOBase.h`), SDL or Win32 CRT/platform headers, optional WMA/dump-voices features.
- **Integration role**:
  - Defines the private ABI and compile-time behavior switches for the whole engine.
- **Risks**:
  - Macro-heavy portability layer can hide subtle platform-specific bugs.
  - Notable apparent typo in SDL branch: `FAudio_strncmp(str1, str2, size)` maps to `SDL_strncmp(str1, str1, size)`.
- **Study notes**:
  - Read first when navigating internals; it explains memory model, lock fields, effect state layout, and resampling math assumptions.

