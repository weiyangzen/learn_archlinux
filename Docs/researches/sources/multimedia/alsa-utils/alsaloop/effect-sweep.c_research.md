# Research: sources/multimedia/alsa-utils/alsaloop/effect-sweep.c

Source group: `group-023220-5e5694706679`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/alsaloop/Makefile.am`
- **Purpose**: Automake build recipe for the `alsaloop` binary and man page packaging.
- **Important symbols/config**:  
  - `AM_CPPFLAGS=-I$(top_srcdir)/include`, `AM_CFLAGS=-D_GNU_SOURCE`  
  - `LDADD=-lm` and conditional `-lsamplerate` under `HAVE_SAMPLERATE`  
  - `alsaloop_SOURCES=alsaloop.c pcmjob.c control.c`
- **Dependencies**: ALSA userspace stack (via source includes), libc/libm, optional libsamplerate.
- **Integration role**: Defines compile-time feature gate for sample-rate conversion support (`USE_SAMPLERATE` path depends on configure result).
- **Risks**: `effect-sweep.c` is not part of `alsaloop_SOURCES`, so effect code is currently not built even though CLI has `-e`.
- **Study notes**: Check top-level `configure.ac` for `HAVE_SAMPLERATE` detection and confirm whether effect support is intentionally dead/experimental.

## `sources/multimedia/alsa-utils/alsaloop/alsaloop.1`
- **Purpose**: User-facing command reference for PCM capture→playback loopback, multi-job config, sync/resampling, and mixer redirection.
- **Important symbols/config**: Documents `--sync` modes (`none/simple/captshift/playshift/samplerate/auto`), `--thread`, `--mixer`, `--ossmixer`, `--prateshift`, latency controls, and daemon mode.
- **Dependencies**: Behavioral dependency on ALSA PCM/CTL features; optional libsamplerate path documented.
- **Integration role**: Contract for CLI behavior implemented mostly in `alsaloop.c` + runtime engine in `pcmjob.c`.
- **Risks**: Potential doc drift: code help includes options like `-a/--slave`, `-w/--workaround`, `-z/--syslog`, `-e/--effect`; manpage excerpt does not show all of these.
- **Study notes**: Validate option parity between `help()` and man page; prioritize sync/slave semantics and failure paths.

## `sources/multimedia/alsa-utils/alsaloop/alsaloop.c`
- **Purpose**: Program entrypoint and orchestration layer: parse CLI/config file, create loopback jobs, group jobs by thread ID, manage signals/daemonization, run worker loops.
- **Important symbols/config**:
  - Global runtime flags: `verbose`, `daemonize`, `workarounds`, `use_syslog`, `quit`, default `xrun/wake`.
  - Core constructors: `create_loopback_handle()`, `create_loopback()`, `set_loop_time()`.
  - Parsing: `parse_config()` + `parse_config_file()` supports one-job-per-line config.
  - Worker runtime: `thread_job1()` initializes/starts each loop then poll-dispatches via `pcmjob_pollfds_*`.
- **Dependencies**: ALSA output/logging, pthreads, POSIX signals/poll, helper APIs from `pcmjob.c` and `control.c`.
- **Integration role**: Bridges UX surface (CLI/config) to low-level stream engine (`pcmjob_*`) and control-routing layer.
- **Risks**:
  - `parse_config_file()` manually tokenizes and mutates argv-like buffers; quoting/escaping edge cases likely.
  - Some allocations/strdup paths are not fully cleaned on all early exits.
  - Signal handling uses `signal()` + `pthread_kill`; behavior can vary across libc/threading environments.
- **Study notes**: Trace job lifecycle (`parse -> add_loop -> thread assignment -> pcmjob_init/start -> poll loop -> done`) for race/error recovery understanding.

## `sources/multimedia/alsa-utils/alsaloop/alsaloop.h`
- **Purpose**: Shared data model and public internal interfaces for loopback runtime.
- **Important symbols/config**:
  - Feature gate: `USE_SAMPLERATE` mapped from `HAVE_SAMPLERATE_H`.
  - Core enums: `sync_type_t`, `slave_type_t`, workaround bits.
  - Main structs: `loopback_handle` (PCM/CTL endpoint state), `loopback` (job state/statistics/sync strategy), mixer mapping structs.
  - Logging macro `logit(...)` routes to syslog or stderr.
  - Cross-module APIs: `pcmjob_*`, `control_*`.
- **Dependencies**: ALSA PCM/CTL types, optional libsamplerate `SRC_STATE/SRC_DATA`.
- **Integration role**: Contract between entrypoint (`alsaloop.c`), stream engine (`pcmjob.c`), and control synchronization (`control.c`).
- **Risks**:
  - Large mutable structs shared across runtime paths increase coupling and state bugs.
  - Bitfields + many counters can be hard to reason about during concurrent event handling.
- **Study notes**: Keep a field map for `loopback_handle.buf_*`, `pitch`, `*_queued`, and `xrun_*`; these drive most timing/sync behavior.

## `sources/multimedia/alsa-utils/alsaloop/control.c`
- **Purpose**: ALSA control-element parsing and bi-directional mixer synchronization (plus OSS mixer mapping via procfs).
- **Important symbols/config**:
  - `control_parse_id()` parses textual control IDs (`name=`, `iface=`, `numid=`, etc.).
  - `control_init()` pipeline: probe source control on playback, create mirror control on capture, optionally map OSS IDs.
  - `control_event()` matches incoming control events and propagates values source↔destination.
- **Dependencies**: ALSA ctl APIs (`snd_ctl_elem_*`), `/proc/asound/card*/oss_mixer` side channel for OSS emulation mapping.
- **Integration role**: Enables user-facing `--mixer` / `--ossmixer` features and event-driven control mirroring during loop operation.
- **Risks**:
  - `add_oss_mixers()` in caller mutates separators and appears to restore `'@'` as `','` (likely typo), which can corrupt parsing state.
  - `id_str()` uses static buffer (not thread-safe).
  - OSS procfs interface is kernel/driver-dependent and may fail silently on modern setups.
- **Study notes**: Verify control-type coverage (only BOOLEAN/INTEGER copied); other ALSA control types are rejected.

## `sources/multimedia/alsa-utils/alsaloop/effect-sweep.c`
- **Purpose**: Intended bandpass sweep DSP effect module.
- **Important symbols/config**: `effect_init/effect_apply/effect_done`, `effect_init_sweep()` tries to register effect with defaults.
- **Dependencies**: ALSA format definitions, math, expected external `register_effect(...)` interface (not shown in this group).
- **Integration role**: Appears experimental/unused; not listed in `Makefile.am` sources.
- **Risks**:
  - Contains multiple compile-time errors/inconsistencies (e.g., `struct lookback` typo, undeclared identifiers `fc/fs/channels`, wrong array indexing, misspelled `struct effectprivate`, missing fields like `lfo_freq`).
  - Even if compiled, DSP logic likely incorrect due to indexing/math mistakes.
- **Study notes**: Treat as dead code unless a separate branch/build glue exists; do not rely on `-e` option without broader repo validation.

## `sources/multimedia/alsa-utils/alsaloop/pcmjob.c`
- **Purpose**: Core real-time engine for ALSA capture/playback looping, buffering, xrun recovery, adaptive sync, and optional libsamplerate conversion.
- **Important symbols/config**:
  - Device setup: `openit()`, `openctl()`, `setparams_*()`.
  - Runtime I/O: `readit()`, `writeit()`, `buf_add()/buf_remove()`, poll handlers.
  - Recovery/sync: `xrun()`, `xrun_sync()`, pitch adaptation in `update_pitch()`.
  - Control-event-driven restart path: `handle_ctl_events()` for slave mode and mixer events.
- **Dependencies**: ALSA PCM/CTL APIs heavily; pthread mutex (serial-open workaround); optional libsamplerate conversion and format coercion logic.
- **Integration role**: Executes each loopback job created by `alsaloop.c`; exposes init/start/stop/poll/state APIs.
- **Risks**:
  - Complex state machine (running/reinit/xrun/stop_pending/slave) with many intertwined counters can regress easily.
  - Buffer and delay arithmetic uses mixed integer/double conversions; edge conditions can cause drift or over/under-compensation.
  - Restart-on-control-change can flap if control events are noisy.
- **Study notes**: Most critical paths to audit: `pcmjob_start()` format/rate negotiation, `pcmjob_pollfds_handle()` loop, and `xrun_sync()` sample-drop/fill logic.

## `sources/multimedia/alsa-utils/alsaloop/test.sh`
- **Purpose**: Manual test harness generating representative single/multi-job configs and launching `alsaloop` with mixer/ossmixer/thread permutations.
- **Important symbols/config**:
  - `test1..test5` cover direct CLI and `--config` modes, daemon mode, multiple threads, varying rates/latencies.
  - `sigusr1()` sends `SIGUSR1` to trigger runtime state dump handler.
- **Dependencies**: Shell tools (`ps`, `grep`, `colrm`, `kill`), local ALSA hardware naming assumptions (`hw:1,0`, `plughw`, `dmix`).
- **Integration role**: Operational smoke-test aid for developers; not an automated CI-grade test suite.
- **Risks**:
  - Hardcoded device topology makes portability low.
  - `colrm`-based PID extraction is brittle.
  - No assertions; failures rely on operator observation/log inspection.
- **Study notes**: Useful for reproducing mixer redirection and multi-thread behavior; convert into deterministic scripted checks if regression testing is needed.

