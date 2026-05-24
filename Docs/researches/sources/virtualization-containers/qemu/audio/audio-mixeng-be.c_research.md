# Research: sources/virtualization-containers/qemu/audio/audio-mixeng-be.c

Source group: `group-036069-042170ced5d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/audio/alsaaudio.c`
- Purpose: ALSA host backend implementation for QEMU’s `AudioMixengBackend` (playback + capture).
- Important symbols/config: `AudioALSA`, `ALSAVoiceOut/In`, `pollhlp`; format mappers `aud_to_alsafmt` / `alsa_to_audfmt`; `alsa_open`; `alsa_enable_out/in`; per-direction options `try_poll`, `buffer_length`, `period_length`, and optional playback `threshold`.
- Dependencies: ALSA PCM API (`snd_pcm_*`), QEMU fd loop (`qemu_set_fd_handler`), generic mixeng helpers (`audio_generic_*`), `audio_run`.
- Integration role: Registers `TYPE_AUDIO_ALSA`; wires class callbacks (`init_*`, `read/write`, `enable_*`, buffering) into mixeng backend framework.
- Risks: Error recovery/state machine handling is subtle (`XRUN`, `SUSPENDED`, `EPIPE`, `ESTRPIPE`); poll path correctness depends on descriptor/revent behavior; requested timing values may be silently adjusted by ALSA.
- Study notes: `audio_alsa_realize()` injects default period/buffer times when not explicitly set; traces are useful for diagnosing poll/event behavior.

### FILE: `sources/virtualization-containers/qemu/audio/audio-be.c`
- Purpose: Thin public dispatch layer for `AudioBackend` operations.
- Important symbols/config: `audio_be_*` wrappers, `audio_be_check`, `audio_be_new`, DBus capability helpers under `CONFIG_GIO`.
- Dependencies: QOM (`object_new`, class dispatch), QAPI audio enums/types, error API.
- Integration role: Decouples callers from concrete backend classes; centralizes default-backend fallback and object realization.
- Risks: Relies on backend class methods being correctly populated; wrapper null-checks can hide misuse until behavior-level failures.
- Study notes: Good entry point to understand backend API surface before reading concrete drivers.

### FILE: `sources/virtualization-containers/qemu/audio/audio-hmp-cmds.c`
- Purpose: Deprecated HMP audio capture commands (`info capture`, `stopcapture`, `wavcapture`).
- Important symbols/config: Global `capture_head`; `CaptureState`; `wav_start_capture`; lookup via `audio_be_by_name`.
- Dependencies: Monitor/HMP interfaces, QDict args, audio capture internals.
- Integration role: Legacy operator tooling layered atop backend capture API.
- Risks: Index-based capture selection is fragile; commands are deprecated since v10.2 and scheduled for removal.
- Study notes: Useful only for legacy behavior tracing; new control paths should use QMP/modern interfaces.

### FILE: `sources/virtualization-containers/qemu/audio/audio-mixeng-be.c`
- Purpose: Core mixing-engine backend implementation (voice lifecycle, resampling, mixing, capture fanout, timer-driven runs).
- Important symbols/config: `nominal_volume`; `audio_run` (`out`/`in`/`capture` phases); `audio_mixeng_backend_*` class methods; generic buffer emulation (`audio_generic_*`); timer control (`audio_reset_timer`).
- Dependencies: `mixeng` conversions/resampler, QEMU timers, runstate/replay hooks, migration/vmstate compatibility shim, QOM classes.
- Integration role: Base class most real backends inherit from; provides shared policy/logic while drivers supply low-level I/O callbacks.
- Risks: Counter/ring-buffer invariants are complex (`total_*`, `mix_buf/conv_buf` positions); pending-disable sequencing can be tricky; replay interactions add edge-case complexity.
- Study notes: Read alongside `audio_template.h` to map generated open/close/init paths and voice pairing behavior.

### FILE: `sources/virtualization-containers/qemu/audio/audio.c`
- Purpose: Global audiodev configuration, validation, default selection, and object registration.
- Important symbols/config: `audio_prio_list`; lists `audiodevs` and `default_audiodevs`; `audio_validate_per_direction_opts`; defaults (`44100`, stereo, `S16`, timer period `10000us`).
- Dependencies: QAPI visitors/clone, QOM object tree (`audiodevs` container), compile-time backend availability.
- Integration role: Converts CLI/QAPI `Audiodev` definitions into realized backend objects and exposes lookup/query helpers.
- Risks: Default backend choice depends on compiled driver priority; invalid option combos (`fixed-settings`/`mixing_engine`/format fields) are fatal.
- Study notes: Key file for understanding how runtime options map to backend behavior before driver-specific code runs.

### FILE: `sources/virtualization-containers/qemu/audio/audio_int.h`
- Purpose: Internal audio subsystem contracts and core structs (HW/SW voices, mixeng backend class).
- Important symbols/config: `HWVoiceOut/In`, `SWVoiceOut/In`, `AudioMixengBackend(Class)`, `CaptureVoiceOut`, `RateCtl`, helper APIs (`audio_run`, buffer utilities, ring helpers).
- Dependencies: Public audio headers + `mixeng.h`; QLIST/QOM types.
- Integration role: Shared ABI-like internal interface between generic mixeng code and all concrete backend drivers.
- Risks: Strong coupling across many modules; invariant violations in these shared fields cascade broadly.
- Study notes: Treat as schema; keep it open while reading drivers/templates.

### FILE: `sources/virtualization-containers/qemu/audio/audio_template.h`
- Purpose: Macro template generating paired `in`/`out` voice-management code.
- Important symbols/config: `audio_init_nb_voices_*`, `audio_pcm_hw_add_*`, `audio_pcm_sw_init_*`, `audio_mixeng_backend_open_*`, close/is_active helpers.
- Dependencies: `audio_int.h` types, mixeng conversion tables, backend class callbacks.
- Integration role: Eliminates duplicated logic for capture/playback voice lifecycle and backend selection policy (`mixing_engine`, `fixed_settings`, voice limits).
- Risks: Macro indirection makes control flow/error paths hard to audit; type-specific behavior hidden behind `glue()` expansions.
- Study notes: Expand mentally in two passes (`DAC` defined/undefined) when debugging voice creation issues.

### FILE: `sources/virtualization-containers/qemu/audio/audio_win_int.c`
- Purpose: Windows audio format conversion helpers for DirectSound path.
- Important symbols/config: `waveformat_from_audio_settings`, `waveformat_to_audio_settings`.
- Dependencies: WinMM structures (`WAVEFORMATEX`), internal `audsettings`.
- Integration role: Normalizes format negotiation between QEMU audio types and Windows APIs.
- Risks: Supports only 1/2 channels and specific bit depths/tags; invalid host-provided formats fail hard.
- Study notes: Keep in sync with supported `AudioFormat` enum expansion.

### FILE: `sources/virtualization-containers/qemu/audio/audio_win_int.h`
- Purpose: Declarations for Windows format-conversion helpers.
- Important symbols/config: Two conversion function prototypes.
- Dependencies: Included by DirectSound backend implementation.
- Integration role: Small interface boundary for `audio_win_int.c`.
- Risks: Minimal; drift risk if signatures change without callers.
- Study notes: Straightforward support header.

### FILE: `sources/virtualization-containers/qemu/audio/coreaudio.m`
- Purpose: macOS CoreAudio playback backend (no capture path here).
- Important symbols/config: `CoreaudioVoiceOut`; device property helpers; IOProc callback `out_device_ioproc`; device-change listener; mutex-wrapped generic buffer ops.
- Dependencies: CoreAudio API, pthread mutex, QEMU BQL/main-loop/audio mixeng.
- Integration role: Implements `AudioMixengBackendClass` output callbacks and bridges QEMU emulation buffer to CoreAudio callback thread.
- Risks: Cross-thread locking/BQL interactions are sensitive; device hot-switch handling must avoid deadlock (explicitly noted in comments); output-only backend constraints.
- Study notes: Backend forces float (`AUDIO_FORMAT_F32`) and derives buffer sizing from `buffer_count` + frame size settings.

### FILE: `sources/virtualization-containers/qemu/audio/dbusaudio.c`
- Purpose: DBus-based audio backend integrated with QEMU DBus display service.
- Important symbols/config: `AudioDbus`, listener hash tables, register listener handlers, `set_dbus_server`, per-voice `RateCtl`, configurable `nsamples`.
- Dependencies: GIO/DBus (`GDBusObjectManagerServer`, proxies/skeletons), UI DBus generated interfaces, optional Unix FD passing.
- Integration role: Exposes audio streams over DBus to external listeners; maps mixeng callbacks to DBus RPC notifications and reads.
- Risks: Input path uses synchronous DBus reads (latency/blocking risk); listener lifecycle and peer disconnect cleanup are critical; cross-platform FD/socket handling differs.
- Study notes: Important for remote/display-audio transport and DBus display coupling (`module_dep("ui-dbus")`).

### FILE: `sources/virtualization-containers/qemu/audio/dsound_template.h`
- Purpose: Shared macro template for DirectSound playback/capture buffer lifecycle and lock/unlock handling.
- Important symbols/config: `dsound_lock_*`, `dsound_unlock_*`, `dsound_init_*`, `dsound_fini_*`; compile-time switch `DSBTYPE_IN`.
- Dependencies: DirectSound COM interfaces, `audio_win_int` converters, generic buffer sizing helpers.
- Integration role: Generates both input and output backend parts used by `dsoundaudio.c`.
- Risks: COM buffer lock semantics and alignment assumptions are failure-prone; macro specialization obscures direction-specific behavior.
- Study notes: Pair with including file to understand final symbol set.

### FILE: `sources/virtualization-containers/qemu/audio/dsoundaudio.c`
- Purpose: Windows DirectSound backend (playback + single capture voice).
- Important symbols/config: `AudioDsound`, `DSoundVoiceOut/In`; HRESULT decoding/logging; enable/read/write buffer-position logic; COM initialization in realize.
- Dependencies: DirectSound/COM APIs, template-generated helpers, `audio_win_int`.
- Integration role: Concrete `TYPE_AUDIO_DSOUND` backend wiring class callbacks for mixeng.
- Risks: Recovery from `BUFFERLOST`/status failures must be correct; ring-position bookkeeping interacts with host cursor semantics; Windows-only COM lifecycle nuances.
- Study notes: Uses template include twice to build in/out paths; read with `dsound_template.h` first.

### FILE: `sources/virtualization-containers/qemu/audio/jackaudio.c`
- Purpose: JACK backend with real-time process callback and internal FIFO bridging to QEMU voice API.
- Important symbols/config: `QJackClient`, `QJackBuffer`, state machine (`DISCONNECTED/RUNNING/SHUTDOWN`), reconnect logic, port auto-connect options.
- Dependencies: JACK client API, QEMU atomics/BH/mutex, audio mixeng interfaces.
- Integration role: Provides low-latency Linux/Unix pro-audio integration with callback-driven host timing.
- Risks: Real-time callback/threading correctness is critical; FIFO uses atomic `used` with non-atomic ptr fields (careful ordering assumptions); reconnection is packet-throttled, so recovery may lag.
- Study notes: Backend forces float PCM path and reports host sample rate/buffer size to guest-side voice setup.

### FILE: `sources/virtualization-containers/qemu/audio/meson.build`
- Purpose: Build graph for audio core and optional backend modules.
- Important symbols/config: Core `audio_ss`; deprecated HMP/wavcapture added to `system_ss`; conditional `audio_modules` for `alsa/coreaudio/dsound/.../dbus`.
- Dependencies: Feature probes (`alsa`, `jack`, `dbus_display`, `gio`, etc.).
- Integration role: Decides which drivers are compiled and loadable as modules.
- Risks: Feature-gated omissions can change runtime default selection/availability unexpectedly.
- Study notes: `CONFIG_AUDIO_DRIVERS` ordering in build config influences `audio_prio_list` behavior in `audio.c`.

### FILE: `sources/virtualization-containers/qemu/audio/mixeng.c`
- Purpose: Mixing engine primitives: PCM<->internal sample conversion, clipping, resampling, volume, replay sample helpers.
- Important symbols/config: Generated conversion tables `mixeng_conv`, `mixeng_clip`, float variants, resampler (`st_rate_*`), `mixeng_volume`.
- Dependencies: `mixeng_template.h`, `rate_template.h`, audio format helpers, endian helpers.
- Integration role: Fundamental DSP layer consumed by mixeng backend and templates.
- Risks: Numeric scaling/saturation correctness is central; float-mode replay explicitly unsupported and aborts; macro-generated code can hide edge behavior.
- Study notes: `st_rate_frames_in/out` are key to buffer-size math in higher layers.

### FILE: `sources/virtualization-containers/qemu/audio/mixeng.h`
- Purpose: Public internal header for mixing engine types/functions.
- Important symbols/config: `st_sample`, `mixeng_volume`, conversion/clip table declarations, resampler API.
- Dependencies: `FLOAT_MIXENG` build mode changes numeric representation.
- Integration role: Contract between DSP implementation (`mixeng.c`) and audio backend logic.
- Risks: Build-mode-dependent numeric type differences can change behavior/perf/precision.
- Study notes: Understand table index dimensions to trace converter selection bugs quickly.

### FILE: `sources/virtualization-containers/qemu/audio/mixeng_template.h`
- Purpose: Macro template generating integer/float converter and clipper functions for sample widths/endian/sign/channel layouts.
- Important symbols/config: `conv_*`, `clip_*`, `SIGNED`/`BSIZE`/`ENDIAN_CONVERSION` specializations.
- Dependencies: Preprocessor specialization from `mixeng.c`.
- Integration role: Produces bulk of conversion function matrix used by `mixeng_conv` / `mixeng_clip`.
- Risks: Macro parameter mistakes can silently generate wrong conversion semantics; clipping boundaries are easy to regress.
- Study notes: Useful to validate exact arithmetic when investigating distortion/clipping reports.

### FILE: `sources/virtualization-containers/qemu/audio/noaudio.c`
- Purpose: Null/timer-emulated backend that consumes/produces audio at rate without real device I/O.
- Important symbols/config: `NoVoiceOut/In` with `RateCtl`; `no_write`, `no_read`, `no_enable_*`.
- Dependencies: Generic mixeng buffer helpers, rate-control helpers, PCM clear utility.
- Integration role: Fallback backend (`audio-none`) and useful baseline for timing behavior.
- Risks: No real hardware feedback, so can mask device-specific bugs; fixed sample buffer (`1024`) is synthetic.
- Study notes: Good reference for minimal backend implementation pattern.

### FILE: `sources/virtualization-containers/qemu/audio/ossaudio.c`
- Purpose: OSS backend for playback/capture with optional poll mode and mmap output path.
- Important symbols/config: `OSSVoiceOut/In`; `oss_open` ioctl negotiation; format mappers; mmap + trigger handling; per-direction `try_poll` defaults.
- Dependencies: OSS ioctls (`SNDCTL_*`), Unix fd polling/main-loop hooks, QAPI OSS options.
- Integration role: Concrete Unix backend integrating legacy OSS devices into mixeng framework.
- Risks: Heavy ioctl/platform variance (`USE_DSP_POLICY` paths, FreeBSD quirks); mmap/trigger sequencing is fragile; poll and mmap modes diverge in behavior.
- Study notes: `audio_oss_realize` validates device path accessibility early; output path has both generic-buffer and direct-mmap strategies.

