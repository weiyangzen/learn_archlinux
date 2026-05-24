# Research: sources/gaming/wine/dlls/winecoreaudio.drv/coreaudio.c

Source group: `group-019724-ade3daabebda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/winecoreaudio.drv/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/winecoreaudio.drv/Makefile.in)
- **Purpose:** Build recipe for the macOS Wine audio unixlib module.
- **Important symbols/configuration:** `UNIXLIB = winecoreaudio.so`; links `UNIX_LIBS = $(COREAUDIO_LIBS)`; compiles `coreaudio.c` and `coremidi.c`.
- **Dependencies:** Build-time dependency on CoreAudio link flags via `COREAUDIO_LIBS`.
- **Integration role:** Defines the native side shared object consumed by Wine’s unixlib call bridge for audio + MIDI.
- **Risks:** Missing/incorrect `COREAUDIO_LIBS` will fail link or produce runtime symbol errors on macOS.
- **Study notes:** Minimal file; most behavior is in `coreaudio.c` and `coremidi.c`.

### [sources/gaming/wine/dlls/winecoreaudio.drv/coreaudio.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/winecoreaudio.drv/coreaudio.c)
- **Purpose:** Main CoreAudio backend implementing Wine `IAudioClient`-style unixlib operations for render/capture streams, endpoint enumeration, format negotiation, timing, buffering, volume, and WOW64 marshaling.
- **Important symbols/configuration:**
  - `struct coreaudio_stream`: central stream state (AudioUnit, converter, ring buffers, offsets, period, flags, event/timer thread).
  - `def_period`/`min_period`: fixed reported device periods.
  - Core callbacks: `ca_render_cb` (playback pull), `ca_capture_cb` (capture pull), `feed_cb` + `capture_resample`.
  - Setup path: `unix_create_stream` -> `get_audiounit` -> `ca_setup_audiounit` -> callback registration -> `AudioUnitInitialize` -> `AudioOutputUnitStart`.
  - Endpoint/format path: `unix_get_endpoint_ids`, `unix_get_mix_format`, `unix_is_format_supported`, channel mapping helpers (`convert_channel_layout`, `get_channel_mask`).
  - Buffer API path: `unix_get_render_buffer`/`unix_release_render_buffer`, `unix_get_capture_buffer`/`unix_release_capture_buffer`, `unix_get_current_padding`.
  - Dispatch tables: `__wine_unix_call_funcs` and `__wine_unix_call_wow64_funcs` mapped to `funcs_count`.
- **Dependencies:**
  - macOS frameworks: CoreAudio, AudioToolbox (AudioConverter), AudioUnit, `os_unfair_lock`.
  - Wine/NT side: `wine/unixlib.h`, `mmdeviceapi`, `audioclient`, `NtAllocateVirtualMemory`, `NtDelayExecution`, `NtQueryPerformanceCounter`, threading helpers.
  - Local interface structs from `unixlib.h` (pulled via `../mmdevapi/unixlib.h`).
- **Integration role:** This is the audio engine layer between Windows audio semantics and macOS HAL behavior, including 32-bit-on-64-bit thunk support.
- **Risks:**
  - Real-time callback safety: callbacks may `malloc/free` (`wrap_buffer`, `resamp_buffer`) under load, which is latency-risky.
  - Stubbed functionality: `unix_get_prop_value` returns `E_NOTIMPL`; device-position mode in `unix_get_position` is unimplemented.
  - Timing model mismatch risk: software timer loop (`unix_timer_loop`) approximates period signaling independently from HAL callback timing.
  - Buffer accounting complexity: many ring-buffer offsets and wrap paths; easy regression area for underrun/overrun/order errors.
  - Capture resampling heuristic (`> resamp_period_frames * 2`) may affect latency/packet cadence.
- **Study notes:**
  - Read in this order: stream lifecycle (`create/start/stop/reset/release`) -> render path -> capture path -> format/layout conversion -> dispatch tables/WOW64 thunk layer.
  - Pay attention to lock boundaries around shared counters (`held_frames`, offsets, `getbuf_last`) and to semantics differences between shared/exclusive mode in position/frequency reporting.

### [sources/gaming/wine/dlls/winecoreaudio.drv/coreaudio.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/winecoreaudio.drv/coreaudio.h)
- **Purpose:** Small helper header for CoreAudio debug formatting.
- **Important symbols/configuration:** `coreaudio_dbgstr_fourcc(INT32 fourcc)` converts `OSStatus`/FourCC to printable debug text.
- **Dependencies:** `wine/debug.h`.
- **Integration role:** Used by MIDI/audio code paths for readable error logs from Apple APIs.
- **Risks:** None major; stack buffer is local and returned via Wine debug helpers (safe in intended usage).
- **Study notes:** Utility-only; no state or protocol logic.

### [sources/gaming/wine/dlls/winecoreaudio.drv/coremidi.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/winecoreaudio.drv/coremidi.c)
- **Purpose:** CoreMIDI backend implementing WinMM-style MIDI in/out/synth operations and async notification delivery, plus WOW64 marshaling.
- **Important symbols/configuration:**
  - Device state: `struct midi_dest` (output/synth), `struct midi_src` (input/capture queue).
  - Global runtime: `midi_client`, ports (`midi_out_port`, `midi_in_port`), `dests`/`srcs`, counts.
  - Notification ring: `notify_buffer` + `notify_mutex/cond`, sentinel design (`NOTIFY_BUFFER_SIZE`), `notify_post`, `unix_midi_notify_wait`.
  - Input callback pipeline: `midi_in_read_proc` -> `process_small_packet` / `process_sysex_packet`.
  - Output pipeline: `midi_out_data`, `midi_out_long_data`, optional synth path using AUGraph (`synth_unit_*`) and `MusicDeviceMIDIEvent`.
  - Message dispatchers: `unix_midi_out_message`, `unix_midi_in_message`.
  - WOW64 adapters for descriptors/headers/notify (`*_32` structs and `unix_wow64_midi_*`).
- **Dependencies:**
  - macOS frameworks: CoreMIDI, AudioUnit, AudioToolbox, mach timing.
  - POSIX threading: `pthread_mutex`, `pthread_cond`.
  - Wine multimedia headers: `mmsystem.h`, `mmddk.h`, plus unixlib bridge definitions.
- **Integration role:** Complements `coreaudio.c` by providing MIDI device enumeration, open/close/control, packet translation, and callback-compatible notifications for Windows multimedia APIs.
- **Risks:**
  - Notification overflow policy drops oldest events when full; possible lost MIDI notifications under heavy load.
  - Some behavior is partial/legacy (`FIXME` paths, limited synth count `MAX_MIDI_SYNTHS 1`, limited flag support).
  - Sysex buffering depends on app-provided queued headers; insufficient queueing can truncate/fragment expected message flow.
  - Mixed-thread context constraints are strict (CoreMIDI callback avoids Win32-dependent operations); future edits can easily violate this.
- **Study notes:**
  - Separate mental models for `MOD_SYNTH` vs `MOD_MIDIPORT`.
  - Track ownership/lifetime of `MIDIHDR` carefully, especially in WOW64 where temporary native headers are allocated/freed around notifications.

### [sources/gaming/wine/dlls/winecoreaudio.drv/unixlib.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/winecoreaudio.drv/unixlib.h)
- **Purpose:** Driver-local unixlib interface declarations shared across `coreaudio.c` and `coremidi.c`.
- **Important symbols/configuration:** Includes `../mmdevapi/unixlib.h` for shared parameter structs; declares MIDI entry points and WOW64 MIDI entry points.
- **Dependencies:** Tight coupling to mmdevapi unixlib ABI definitions.
- **Integration role:** Header contract for function signatures used in unixlib dispatch tables.
- **Risks:** ABI drift risk if mmdevapi unixlib structs/enums change without synchronized updates.
- **Study notes:** Treat as ABI surface; verify against dispatch table order and `funcs_count` expectations when modifying entry points.

