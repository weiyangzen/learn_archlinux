# Research: sources/gaming/wine/dlls/dsound/sound3d.c

Source group: `group-018790-ebc0d8dc1779`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dsound/sound3d.c`

**Purpose**
- Implements Wine DirectSound 3D behavior for per-buffer spatialization and listener control.
- Contains both DSP-side calculations (`DSOUND_Calc3DBuffer`) and COM interfaces for `IDirectSound3DBuffer` / `IDirectSound3DListener`.

**Important symbols and configuration**
- `DEFAULT_VELOCITY 360`: speed-of-sound constant used in Doppler math (comment says matches native behavior).
- Vector/math helpers: `ScalarProduct`, `VectorProduct`, `VectorMagnitude`, `AngleBetweenVectorsRad/Deg`, `ProjectVector`.
- Core mixing path:
  - `DSOUND_Calc3DBuffer()` computes final `lVolume`, per-channel amp factors, and shifted `freq`.
  - Distance attenuation: logarithmic millibel adjustment from min-distance reference.
  - Cone attenuation: interpolates between inside/outside cone angles and `lConeOutsideVolume`.
  - Doppler: projects relative velocity on source-listener vector, clamps velocity contribution, clamps frequency to `DSBFREQUENCY_MIN/MAX`.
  - Speaker distribution: uses `speaker_angles` + equal-power (`sqrtf`) interpolation; handles LFE separately.
- Mode handling:
  - `DS3DMODE_NORMAL`: world-relative source/listener vectors.
  - `DS3DMODE_HEADRELATIVE`: source relative to listener head.
  - default/disabled: bypasses 3D and restores base volume/frequency path.
- Deferred/immediate application:
  - Setters honor `DS3D_IMMEDIATE` by recalculating now; otherwise mark `*_need_recalc`.

**Dependencies**
- Internal headers/types: `dsound.h`, `dsound_private.h`, `IDirectSoundBufferImpl`, `DS3DBUFFER`, `DS3DLISTENER`.
- Internal engine hooks: `DSOUND_RecalcVolPan`, `DSOUND_RecalcFormat`, `secondarybuffer_destroy`, `capped_refcount_dec`.
- Device state coupling: `device->ds3dl`, `pwfx->nChannels`, `speaker_angles`, `speaker_num`, `lfe_channel`, buffer array + locks.
- Uses SRW locks (`AcquireSRWLockExclusive`) for buffer mutation and listener-triggered per-buffer recalculation.

**Integration role**
- Sits between API-facing 3D parameter setters/getters and low-level mixer format/volume state.
- Listener updates propagate to all buffers through `DSOUND_ChangeListener()`, which recalculates buffers flagged for recompute.
- Vtables `ds3dbvt` and `ds3dlvt` expose this behavior as DirectSound COM interfaces.

**Risks / edge cases visible in file**
- Validation is inconsistent:
  - Many getter methods dereference output pointers without null checks.
  - `IDirectSound3DListenerImpl_SetAllParameters` copies struct without null/size validation (unlike buffer `SetAllParameters` and listener getter).
- Concurrency is acknowledged as imperfect in file header; listener setters mostly mutate shared listener state without explicit listener-level locking.
- Recalc flag behavior is slightly odd in several setters: even after immediate mix, `*_need_recalc` is set `TRUE`, potentially causing extra recompute later.
- Numeric robustness partly handled (`NaN` guards, angle clamping), but divide-by-small/precision sensitivity remains in geometric calculations.

**Study notes**
- For behavior tracing, follow this path: `Set*` (buffer/listener) -> `DSOUND_Mix3DBuffer` / `DSOUND_ChangeListener` -> `DSOUND_Calc3DBuffer` -> `DSOUND_RecalcFormat`.
- If comparing with native behavior, prioritize:
  1. distance attenuation curve,
  2. cone interpolation,
  3. Doppler clamp/model,
  4. speaker-angle panning and LFE routing.
- The top-of-file TODO list is still relevant context for limitations (focus/cooperative level, hardware 3D usage, locking completeness).

