# Research: sources/multimedia/pipewire/pipewire-alsa/alsa-plugins/pcm_pipewire.c

Source group: `group-025530-e033b1e91025`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/pipewire-alsa/alsa-plugins/ctl_pipewire.c`

- **Purpose**: Implements an ALSA control (`snd_ctl_ext`) plugin that exposes PipeWire sink/source mute + volume as mixer controls (`Capture Volume/Switch`, `Master Playback Volume/Switch`).
- **Important symbols/config**:
  - `snd_ctl_pipewire_t`: core plugin state (PipeWire loop/core/registry/metadata, default sink/source names, cached volume/mute, update flags, eventfd).
  - Volume mapping: `volume_from_linear()`, `volume_to_linear()`, `DEFAULT_VOLUME_METHOD` (`cubic` or `linear`) via property `alsa.volume-method`.
  - Control callbacks in `pipewire_ext_callback` (`elem_count`, `read_integer`, `write_integer`, events, poll).
  - Default target selection from metadata keys `default.audio.sink` / `default.audio.source`; fallback to highest-priority node.
  - Writes happen through `set_volume_mute()` using either node `SPA_PARAM_Props` or device route `SPA_PARAM_Route` when device-scoped control is detected.
- **Dependencies**:
  - ALSA control external API (`alsa/control_external.h`).
  - PipeWire core/registry/metadata/device/node APIs.
  - SPA pod/json/param helpers for parsing and param building.
  - `mathlib` required (uses `cbrtf`, `lroundf`).
- **Integration role**:
  - Bridges ALSA mixer clients (e.g., `alsamixer`) to PipeWire graph state.
  - Tracks registry globals (`Node`, `Device`, `Metadata`) and publishes ALSA control events via eventfd + `poll_revents`.
  - Applies ALSA writes back to PipeWire and synchronizes with `pw_core_sync`.
- **Risks/edge cases**:
  - `volume_equal()` compares `long values[]` using `sizeof(float) * channels`; likely size mismatch risk on platforms where `sizeof(long) != sizeof(float)`.
  - Control visibility depends on `default_source/default_sink` being non-empty; missing metadata can hide controls.
  - Permission checks (`PW_PERM_W|PW_PERM_X`) may cause `-EPERM` on write.
  - Uses fixed 1024-byte buffers for names/properties parsing; truncation is possible for long names.
- **Study notes**:
  - Trace event flow: `registry_event_global` → `node/device/metadata` callbacks → `pipewire_update_volume` → ALSA event signaling.
  - Verify behavior when node-level and device-route-level volume both exist.
  - Confirm `alsa.volume-method` impact against user-perceived loudness curves.

---

## `sources/multimedia/pipewire/pipewire-alsa/alsa-plugins/meson.build`

- **Purpose**: Builds and installs PipeWire ALSA plugins as shared ALSA modules.
- **Important symbols/config**:
  - PCM plugin target: `asound_module_pcm_pipewire` from `pcm_pipewire.c`.
  - CTL plugin target: `asound_module_ctl_pipewire` from `ctl_pipewire.c`.
  - Common compile arg: `-DPIC`.
  - Install path: `${pipewire_libdir}/alsa-lib`.
- **Dependencies**:
  - Both: `pipewire_dep`, `alsa_dep`.
  - CTL additionally links `mathlib` (needed for volume curve math functions).
- **Integration role**:
  - Produces runtime-loadable ALSA modules (`asound_module_*`) that ALSA config can reference.
- **Risks/edge cases**:
  - Missing `mathlib` linkage would break CTL build/runtime symbols.
  - Install dir must match ALSA module search path expectations.
- **Study notes**:
  - Check top-level meson options for `pipewire_libdir` resolution on target distro layout.

---

## `sources/multimedia/pipewire/pipewire-alsa/alsa-plugins/pcm_pipewire.c`

- **Purpose**: Implements ALSA PCM ioplug backend over PipeWire streams for playback/capture.
- **Important symbols/config**:
  - `snd_pcm_pipewire_t`: full transport/state (ioplug handle, loop/core/stream, hw pointers, delay accounting, negotiated format, constraints).
  - ALSA callbacks in `pipewire_pcm_callback`: start/stop/pause/prepare/drain/pointer/delay/hw/sw params/chmap/poll.
  - Stream callbacks: `on_stream_param_changed`, `on_stream_process`, `on_stream_drained`, `on_stream_state_changed`.
  - Format mapping in `snd_pcm_pipewire_hw_params()` covers raw PCM + DSD cases, endian/planar handling, stride/block computation.
  - Runtime constraints from properties (`alsa.access`, `alsa.format`, `alsa.rate`, `alsa.channels`, `alsa.period-bytes`, `alsa.buffer-bytes`, `alsa.periods`) parsed by `parse_value()` and applied via `snd_pcm_ioplug_set_param_*`.
  - Node/property defaults and overrides via ALSA config, env vars `PIPEWIRE_ALSA`, `PIPEWIRE_NODE`.
- **Dependencies**:
  - ALSA PCM external/ioplug APIs.
  - PipeWire stream/core APIs and SPA audio/JSON/atomic helpers.
  - POSIX facilities (`eventfd` via SPA system, fopencookie logging).
- **Integration role**:
  - Presents a normal ALSA PCM device while moving audio frames through PipeWire buffers.
  - Manages activation/backpressure with `min_avail`, poll fd signaling, and ALSA appl/hw pointer updates.
  - Handles stream negotiation and dynamic latency/rate property updates.
- **Risks/edge cases**:
  - XRUN handling sets `xrun_detected` when underflow/overflow path hits partial transfer; client behavior depends on recovery logic.
  - Complex delay accounting (`seq`, `transferred`, `buffered`, `now`) is concurrency-sensitive.
  - `log_write()` returns remaining `size` after consuming (effectively 0), which may be non-ideal for expected write semantics.
  - DSD support is constrained; mismatch in negotiated interleave/bitorder forces error.
- **Study notes**:
  - Follow startup path: `SND_PCM_PLUGIN_DEFINE_FUNC(pipewire)` → config parsing → `snd_pcm_pipewire_open()` → ioplug create → `prepare()` negotiation.
  - Validate poll/readiness behavior for both playback and capture under low-latency settings.
  - Inspect how ALSA `sw_params` updates propagate to PipeWire node latency at runtime.

