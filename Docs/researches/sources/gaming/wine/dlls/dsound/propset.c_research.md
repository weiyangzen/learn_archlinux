# Research: sources/gaming/wine/dlls/dsound/propset.c

Source group: `group-018789-98ecee82f800`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dsound/fir.h`
- **Purpose:** Static FIR coefficient table used by DirectSound resampling in `mixer.c` (both upsample and downsample paths).
- **Important symbols/config:** `fir_width_shift=6` (`fir_width=64`), `fir_step_shift=7` (`fir_step=128`), `fir[]` contains polyphase/interpolation data. The header comment documents generation via Parks–McClellan (`firpm`) with 44.1 kHz design assumptions, 19 kHz passband, 23.6 kHz stopband.
- **Layout details:** Coefficients are transposed for cache-friendly phase access; an extra final row is appended so interpolation can safely overflow into it (simplifies indexing math).
- **Integration role:** `downsample()`/`upsample()` in `mixer.c` index `fir[]` using fixed-point phase (`idx`) and linearly blend adjacent phase rows.
- **Risks:** This is precomputed DSP data; accidental edits silently degrade quality/stability. Generation assumptions (transition band, scaling by `fir_step`) are tightly coupled to mixer math.
- **Study notes:** If retuning quality/perf, regenerate coefficients and re-validate aliasing/rejection plus index bounds in resampler loops.

### `sources/gaming/wine/dlls/dsound/mixer.c`
- **Purpose:** Core secondary-buffer mixing engine: format conversion, resampling, per-buffer gain/pan, notification signaling, and feeding WASAPI render buffers.
- **Important symbols/config:** `FREQ_ADJUST_SHIFT=32`, `FIXED_0_32_TO_FLOAT`, `dsb->freqAdjustNum/Den`, `dsb->freqAccNum`, `dsb->firgain`, channel conversion function pointers (`get/put/get_aux/put_aux`), `fir[]` from `fir.h`.
- **Resampling path:**  
  - `cp_fields_noresample()` for 1:1 rate copy.  
  - `cp_fields_resample()` builds non-interleaved float input, calls `resample()` -> `upsample()`/`downsample()`.  
  - Fixed-point accumulators + masked low bits keep phase float (`rem`/`rem_inv`) in sync with integer phase to avoid drift artifacts.
- **Format/channel mapping:** `DSOUND_RecalcFormat()` selects channel remap functions (mono/stereo/quad/5.1/7.1 cases), computes write lead and FIR gain, and handles unsupported conversions with fallbacks/FIXME.
- **Notifications:** `DSOUND_CheckEvent()` expects sorted notify offsets and uses binary search + wrap handling.
- **Thread/render integration:** `DSOUND_PerformMix()` queries WASAPI padding, computes writable frames, mixes all active secondary buffers into either float path (`normfunction==NULL`) or intermediate float then normalize-to-device format.
- **Risks:** DSP correctness depends on exact fixed-point/phase coupling; small arithmetic changes can introduce artifacts. Large dynamic reallocs (`cp_buffer`/`tmp_buffer`) and many format branches are maintenance hotspots. Some channel conversions intentionally unimplemented.
- **Study notes:** Good breakpoints: `DSOUND_RecalcFormat`, `cp_fields_resample`, `resample`, `DSOUND_PerformMix`. Validate with rate-change stress and looping/non-looping edge cases.

### `sources/gaming/wine/dlls/dsound/primary.c`
- **Purpose:** Primary device/buffer lifecycle and `IDirectSoundBuffer` behavior for the primary buffer, including WASAPI reopen/reformat logic.
- **Important symbols/config:** `speaker_config_to_channel_mask()`, `DSOUND_FindSpeakerConfig()`, `DSOUND_WaveFormat()`, `DSOUND_ReopenDevice()`, `DSOUND_PrimaryOpen()`, `primarybuffer_SetFormat()`.
- **Device init/reopen flow:** Activates `IAudioClient`, chooses mix/forced format, initializes shared stream with event callback/autoconvert, starts client, gets latency/buffer sizes, then reopens primary buffer and recalculates all secondary formats.
- **Primary buffer COM behavior:** Implements volume/pan/frequency/status/lock/unlock/play/stop semantics with DirectSound constraints (`DSSCL_WRITEPRIMARY`, control availability flags, etc.).
- **Integration role:** Central coordinator between WASAPI device format and secondary mixer expectations; calls `DSOUND_RecalcFormat()` for every secondary buffer after format changes.
- **Risks:** File TODO notes failure paths can leave unusable state after `PrimarySetFormat`/reopen failure. Heavy state mutation under locks plus COM failures require careful rollback correctness.
- **Study notes:** Trace format renegotiation and error handling around `DSOUND_ReopenDevice` + `primarybuffer_SetFormat`; this is the highest-impact path for compatibility issues.

### `sources/gaming/wine/dlls/dsound/propset.c`
- **Purpose:** Implements private `IKsPropertySet` handling for `DSPROPSETID_DirectSoundDevice` (enumeration, description, wave-device mapping; A/W and legacy “1” variants).
- **Important symbols/config:** `IKsPrivatePropertySetImpl`, `DSPROPERTY_*` handlers, `enum_callback`, `search_callback`, conversions `DSPROPERTY_descWtoA` / `DSPROPERTY_descWto1`.
- **Dependency surface:** Uses MMDevice/property-store APIs (`IMMDevice`, `IPropertyStore`, `PKEY_AudioEndpoint_PhysicalSpeakers`, `DEVPKEY_Device_FriendlyName`) plus dsound helpers (`enumerate_mmdevices`, `get_mmdevice`, GUID maps).
- **Integration role:** Compatibility bridge for older DirectSound property-set callers expecting device discovery/metadata contracts across ANSI/Unicode/legacy structures.
- **Risks:** Memory ownership is contract-sensitive (malloc/wcsdup strings returned through property payloads/callbacks). Any mismatch in callback lifetime/encoding conversions can leak or corrupt caller expectations.
- **Study notes:** Verify behavior with both render/capture flows and all enum/description variants; check callback return handling and `pcbReturned` consistency for legacy apps.

