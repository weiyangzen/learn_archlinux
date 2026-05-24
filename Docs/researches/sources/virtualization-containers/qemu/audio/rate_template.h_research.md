# Research: sources/virtualization-containers/qemu/audio/rate_template.h

Source group: `group-036070-2788290e2e18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/audio/paaudio.c`
- **Purpose:** PulseAudio backend for QEMU `AudioMixengBackend`; implements playback/capture stream lifecycle, buffer I/O, and volume/mute control.
- **Important symbols/config:** `AudioPa`, shared `PAConnection` pool (`pa_conns` + `refcount`), `PAVoiceOut/In`, `qpa_init_*`, `qpa_read/write`, `qpa_get/put_buffer_*`, `qpa_volume_*`; default per-direction latency set to `46440` usec when absent.
- **Dependencies:** QEMU audio core (`audio_int.h`, `qemu/audio.h`), QOM type system, QAPI `AudiodevPa*` options, PulseAudio threaded API (`pa_threaded_mainloop`, `pa_context`, `pa_stream`).
- **Integration role:** Registers `TYPE_AUDIO_PA` and wires backend hooks in `audio_pa_class_init`; reuses one PulseAudio connection across multiple backend instances targeting same `server`.
- **Risks/edge cases:** heavy lock/state dependence (`CHECK_DEAD_GOTO`); unsupported channel counts outside `{1,2,6,8}`; environment precheck (`XDG_RUNTIME_DIR` + pidfile stat) may fail local/nonstandard setups; TODO indicates fragile multichannel mapping assumptions.
- **Study notes:** Good reference for backend pattern with shared transport object + per-voice streams, explicit stream-state waits, and fallback error logging via `qpa_logerr`.

### `sources/virtualization-containers/qemu/audio/pwaudio.c`
- **Purpose:** PipeWire backend with async stream callbacks and internal ringbuffer bridging between QEMU mix engine and PipeWire process thread.
- **Important symbols/config:** `AudioPw` (thread loop/context/core state), `PWVoice` (stream, ringbuffer, `highwater_mark`, `frame_size`, `req`, volume), `RINGBUFFER_SIZE`=`1<<22`; callbacks `playback_on_process`/`capture_on_process`; init via `qpw_init_*`.
- **Dependencies:** PipeWire (`pw_*`) + SPA (`spa_ringbuffer`, audio format pods), QEMU audio/QOM/QAPI options (`AudiodevPipewire*`), tracepoints from `trace.h`.
- **Integration role:** Registers `TYPE_AUDIO_PW`; uses `audio_generic_run_buffer_{in,out}` while custom read/write feed/drain the SPA ringbuffer; enable/disable maps to `pw_stream_set_active`.
- **Risks/edge cases:** potential overrun/underrun paths logged but not fully recovered; `highwater_mark` flow control depends on latency math and may throttle aggressively; wait/sync error signaling (`wait_resync`) is subtle and thread-loop correctness critical.
- **Study notes:** Key difference from PulseAudio/SDL is callback-driven stream processing with explicit ring decoupling; trace events (`pw_*`) are central for debugging timing/flow issues.

### `sources/virtualization-containers/qemu/audio/rate_template.h`
- **Purpose:** Template resampler core used by mix engine to convert input sample rate to output rate via linear interpolation.
- **Important symbols/config:** macro-driven `NAME`/`OP`; state in `struct rate` (`ipos`, `opos`, `opos_inc`, `ilast`); fast path when `opos_inc == (1ULL + UINT_MAX)` (1:1 copy).
- **Dependencies:** compile-time macros (`FLOAT_MIXENG`, `RECIPROCAL`) and `struct st_sample`/`struct rate` definitions from including context.
- **Integration role:** Included multiple times with different macro bindings to generate concrete conversion/mixing functions.
- **Risks/edge cases:** interpolation precision differs int vs float path; wraparound logic (`ipos >= 0x10001`) prevents overflow but is easy to misreason about; malformed caller-provided `*isamp/*osamp` constraints can truncate unexpectedly.
- **Study notes:** Read this as generated-code template, not standalone unit; understand `ipos/opos` fixed-point scheme first, then fast path and `the_end` accounting.

### `sources/virtualization-containers/qemu/audio/sdlaudio.c`
- **Purpose:** SDL audio backend handling playback and capture through SDL device callbacks plus QEMU generic ringbuffer helpers.
- **Important symbols/config:** `SDLVoiceOut/In`, `sdl_open`, callback pair `sdl_callback_out/in`, macro-generated lock wrappers around `audio_generic_*`; per-direction init via `sdl_init_*`.
- **Dependencies:** SDL audio/thread APIs, pthread signal-mask handling on non-Windows, QEMU audio core and QAPI `AudiodevSdl*`.
- **Integration role:** Registers `TYPE_AUDIO_SDL`; backend methods mostly delegate to `audio_generic_*` with `SDL_LockAudioDevice` wrappers for thread safety.
- **Risks/edge cases:** signal mask manipulation failure can terminate process; init failure path calls `qapi_free_Audiodev(dev)` in realize (ownership-sensitive); callback-driven pending buffer accounting must stay consistent to avoid underrun/overrun artifacts.
- **Study notes:** Useful example of backend that outsources most data-path logic to generic helpers and focuses on host API synchronization.

### `sources/virtualization-containers/qemu/audio/sndioaudio.c`
- **Purpose:** sndio backend using nonblocking device I/O integrated into QEMU main loop fd handlers.
- **Important symbols/config:** unified `SndioVoice` for in/out, poll descriptor management (`sndio_poll_wait/clear/event`), device init/param negotiation (`sndio_init`), default latency `SNDIO_LATENCY_US=50000`.
- **Dependencies:** libsndio (`sio_*`), `poll`, QEMU main-loop fd callbacks (`qemu_set_fd_handler`), QEMU audio generic functions.
- **Integration role:** Registers `TYPE_AUDIO_SNDIO`; uses custom buffer/get/put for both directions and generic `audio_generic_write/read` for transfer logic.
- **Risks/edge cases:** TODO notes separate playback/record devices can drift (no duplex sync); event re-registration complexity can mis-handle state if callbacks race with enable changes; strict parameter checks may reject unexpected host conversions.
- **Study notes:** Good model for fd-driven backend without dedicated audio thread; track `sndio_pos` vs `qemu_pos` semantics carefully.

### `sources/virtualization-containers/qemu/audio/spiceaudio.c`
- **Purpose:** SPICE-transport audio backend for remote playback/record through SPICE server interfaces.
- **Important symbols/config:** `SpiceVoiceOut/In` with `RateCtl`; fixed sample window constants `LINE_OUT_SAMPLES`/`LINE_IN_SAMPLES`; interface structs `playback_sif`/`record_sif`; realization guard on `using_spice`.
- **Dependencies:** SPICE server API (`spice_server_*`), QEMU SPICE glue (`qemu_spice`), QEMU audio rate control and generic helpers.
- **Integration role:** Registers `TYPE_AUDIO_SPICE`; exposes one in/out voice max; playback uses get/put buffer path with `audio_rate_*`, capture uses `line_in_read` and generic run loop.
- **Risks/edge cases:** hardcoded stereo assumptions in volume (`assert(vol->channels == 2)`); if client stalls/disconnects, capture injects silence (good for liveness but may mask faults); requires `-spice` runtime.
- **Study notes:** Distinct because host “device” is remote protocol endpoint, so rate control is essential to smooth transport timing.

### `sources/virtualization-containers/qemu/audio/trace-events`
- **Purpose:** Declares tracepoints for QEMU audio subsystem/backends.
- **Important symbols/config:** backend-specific events (`alsa_*`, `oss_*`, `pw_*`, etc.) plus core events (`audio_*`, `audio_mixeng_*`); `pwaudio.c` relies on `pw_state_changed`, `pw_read`, `pw_write`, `pw_vol`, `pw_period`, `pw_audio_init`.
- **Dependencies:** QEMU tracing infrastructure (generated headers from this manifest).
- **Integration role:** Central observability contract; code-side `trace_*` calls compile to these definitions.
- **Risks/edge cases:** missing or stale event definitions break instrumentation builds; trace verbosity can be high in tight audio loops.
- **Study notes:** When debugging timing/capacity bugs, map each backend’s hot-path calls to its corresponding trace entries first.

### `sources/virtualization-containers/qemu/audio/trace.h`
- **Purpose:** Thin include wrapper for generated audio trace API.
- **Important symbols/config:** includes `trace/trace-audio.h` only.
- **Dependencies:** generated trace header from build system.
- **Integration role:** Stable include point for audio sources (`pwaudio.c`, `sndioaudio.c`, etc.) to access `trace_*` functions/macros.
- **Risks/edge cases:** build-generation mismatch (missing generated header) causes compile failures.
- **Study notes:** Minimal file; significance is dependency boundary rather than logic.

### `sources/virtualization-containers/qemu/audio/wavaudio.c`
- **Purpose:** File-output backend writing guest playback stream into a WAV file.
- **Important symbols/config:** `WAVVoiceOut` (`FILE *`, `RateCtl`, `total_samples`), WAV header patching (`le_store`, `wav_fini_out`), output path option `AudiodevWavOptions.path` default `"qemu.wav"`.
- **Dependencies:** stdio file I/O, QEMU audio rate control and backend framework.
- **Integration role:** Registers `TYPE_AUDIO_WAV`; output-only backend (`max_voices_in = 0`) with custom `write` path and generic run-buffer support.
- **Risks/edge cases:** only 8/16-bit PCM supported; 32-bit/float formats rejected; header finalization depends on clean finalize path; write failures are logged but stream continues.
- **Study notes:** Useful for offline capture/testing; showcases minimal backend with no realtime host audio API.

### `sources/virtualization-containers/qemu/audio/wavcapture.c`
- **Purpose:** Capture utility that attaches to an audio backend and dumps captured output to WAV file (separate from `audio-wav` backend type).
- **Important symbols/config:** `WAVState`, capture callbacks (`wav_capture`, `wav_destroy`, `wav_notify`), entrypoint `wav_start_capture(...)`, final header length rewrite on destroy.
- **Dependencies:** QEMU capture API (`audio_be_add_capture`, `audio_be_del_capture`), stdio, QEMU reporting/printing.
- **Integration role:** Runtime capture path used via capture subsystem (`CaptureState`) rather than backend class registration.
- **Risks/edge cases:** supports only 8/16-bit and mono/stereo; partial/abnormal termination risks incorrect header lengths; fwrite/fseek failures only reported.
- **Study notes:** Distinguish clearly from `wavaudio.c`: this is a tap on existing backend output, not a full backend implementation.

