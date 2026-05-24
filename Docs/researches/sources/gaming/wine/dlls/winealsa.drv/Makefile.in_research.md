# Research: sources/gaming/wine/dlls/winealsa.drv/Makefile.in

Source group: `group-019719-068444a966cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/winealsa.drv/Makefile.in`
**Purpose**
- Build definition for Wine’s ALSA unixlib driver module (`winealsa.so`), covering PCM + MIDI implementation units.

**Important symbols/configuration**
- `UNIXLIB = winealsa.so`: output shared unixlib.
- `UNIX_CFLAGS = $(ALSA_CFLAGS)`: injects ALSA compile flags.
- `UNIX_LIBS = $(ALSA_LIBS) $(PTHREAD_LIBS)`: links ALSA + pthreads.
- `SOURCES = alsa.c alsamidi.c`: splits audio engine and MIDI sequencer logic.

**Dependencies**
- ALSA userspace library/toolchain.
- pthread runtime.

**Integration role**
- Packaging boundary tying mmdevapi unix-call entrypoints (`alsa.c`) and MIDI driver messaging (`alsamidi.c`) into one backend.

**Risks**
- Build/runtime failure if ALSA dev/runtime libs mismatch.
- Threading behavior depends on `PTHREAD_LIBS` correctness.

**Study notes**
- This file confirms architecture: one unixlib hosts both PCM and MIDI call dispatch.

---

### `sources/gaming/wine/dlls/winealsa.drv/alsa.c`
**Purpose**
- Core ALSA-backed implementation of Wine audio endpoint enumeration, stream lifecycle, render/capture buffering, timing, format negotiation, property querying, and unixlib dispatch.

**Important symbols/configuration**
- `struct alsa_stream`: central state machine (PCM handle, formats, channel mapping, ring buffer pointers, timer thread state, volumes, lock).
- Timing constants:
  - `def_period = 100000` (10 ms in 100-ns units)
  - `min_period = 50000` (5 ms)
  - `EXTRA_SAFE_RT = 40000` (extra latency safety margin)
- Registry key for manual device lists:
  - `HKCU\Software\Wine\Drivers\winealsa.drv`
  - values `ALSAOutputDevices` / `ALSAInputDevices` (`REG_MULTI_SZ`)
- Channel handling:
  - `map_channels()`, `alsa_channel_map[]`, `need_remapping`, `remap_channels()`
- Buffer/timing flow:
  - periodic worker `alsa_timer_loop()`
  - render path `alsa_write_data()`
  - capture path `alsa_read_data()`
- Export surfaces:
  - `__wine_unix_call_funcs[]` for native
  - `__wine_unix_call_wow64_funcs[]` + many thunk helpers for 32-bit callers on 64-bit builds.

**Dependencies**
- ALSA PCM/CTL APIs (`snd_pcm_*`, `snd_ctl_*`, `snd_card_*`, format masks, recovery helpers).
- Wine/NT internals: `Nt*` APIs, `create_unix_thread`, mmdevapi unixlib structs, `PROPVARIANT/PROPERTYKEY`.
- pthread mutexes for stream synchronization.

**Integration role**
- Acts as the backend implementation behind mmdevapi unixlib function indices (`funcs_count` table contract).
- Provides Windows-like behavior over ALSA:
  - endpoint IDs and friendly naming
  - `IAudioClient`-style shared/exclusive buffer semantics
  - padding/position/latency reporting
  - per-channel software volume
  - endpoint property emulation (device path, physical speakers)
- Bridges WOW64 callers via explicit pointer-size translation wrappers.

**Risks**
- Concurrency sensitivity:
  - timer thread and client calls share mutable stream fields; lock coverage is critical.
- Position/latency are partly inferred (`interp_elapsed_frames`) rather than pure hardware delay; drift/edge inaccuracies possible.
- ALSA recovery paths (`XRUN`, `snd_pcm_recover`, rewind assumptions) may vary by device/plugin.
- Multiple manual memory paths (`malloc/realloc`, `NtAllocateVirtualMemory`) increase leak/corruption risk on rare error branches.
- Property probing reads `/sys/class/sound/.../uevent`; behavior is Linux-specific and may fail in containers/unusual device stacks.
- Some operations intentionally stubbed as `alsa_not_implemented`, so capability is partial by design.

**Study notes**
- Read this as three layers:
  1. endpoint discovery + format capability
  2. stream creation and ring-buffer bookkeeping
  3. unixlib dispatch/thunks.
- `held_frames`, `data_in_alsa_frames`, `lcl_offs_frames`, `wri_offs_frames` are the key invariants for debugging glitches.

---

### `sources/gaming/wine/dlls/winealsa.drv/alsamidi.c`
**Purpose**
- ALSA sequencer-based MIDI backend implementing Windows MIDI in/out message model, device enumeration/caps, event conversion, callback notification queueing, and WOW64 message thunks.

**Important symbols/configuration**
- Device state structs:
  - `struct midi_dest` (output)
  - `struct midi_src` (input)
- Global sequencer/session management:
  - `midi_seq`, `seq_refs`, shared `port_in`, `seq_open()/seq_close()`
- Discovery/init:
  - `alsa_midi_init()` scans ALSA clients/ports twice (internal then external).
- Output path:
  - open/close/reset/short-data/long-data/caps via `midi_out_*`
  - maps Win MIDI messages to ALSA seq events in `midi_out_data()`
- Input path:
  - `rec_thread_proc()` poll loop over ALSA descriptors + cancel pipe
  - event translation + sysex buffering (`handle_regular_event`, `handle_sysex_event`)
- Notification transport:
  - ring buffer `notify_buffer[65]` with sentinel full/empty logic
  - blocking waiter `alsa_midi_notify_wait()`
- 64-bit compatibility:
  - explicit 32-bit struct mirrors (`midi_hdr32`, `notify_context32`, etc.)
  - wrapper entrypoints `alsa_wow64_midi_*`.

**Dependencies**
- ALSA sequencer API (`snd_seq_*`, `snd_midi_event_*`).
- POSIX threading/poll/pipe/time (`pthread`, `poll`, `clock_gettime`, `unistd`).
- Wine MIDI/MM types (`MIDIOPENDESC`, `MIDIHDR`, capability structs, message constants).

**Integration role**
- Exposes MIDI behavior through unixlib calls consumed by Wine’s winmm/mmdev stack.
- Converts between Windows callback-driven MIDI API semantics and ALSA event-driven sequencer model.
- Shares process-wide sequencing resources across devices while preserving per-device open/close semantics.

**Risks**
- Global mutable state (`dests/srcs`, counts, `num_midi_in_started`) can race if call patterns bypass intended serialization.
- `realloc` results for device arrays are not NULL-checked before use.
- Mixed ownership/lifetime in WOW64 input buffering (`MIDIHDR` heap clones freed on notification paths) is delicate.
- Notification ring is bounded; writers block when full, so stalled consumer can backpressure event delivery.
- MIDI support matrix is partial; some flags/messages are ignored or “pretend supported”.

**Study notes**
- For debugging lost MIDI events, inspect:
  1. ALSA subscription connect/disconnect,
  2. record-thread poll/cancel behavior,
  3. notification ring saturation.
- Running status + sysex correction logic are key Windows-compat behavior points.

---

### `sources/gaming/wine/dlls/winealsa.drv/unixlib.h`
**Purpose**
- Minimal interface header binding this driver’s MIDI entrypoints to the shared mmdevapi unixlib contract.

**Important symbols/configuration**
- Includes `../mmdevapi/unixlib.h` (shared structs/dispatch contracts).
- Declares native MIDI unixlib handlers:
  - `alsa_midi_release`
  - `alsa_midi_out_message`
  - `alsa_midi_in_message`
  - `alsa_midi_notify_wait`
- Declares WOW64 MIDI handlers under `_WIN64`.

**Dependencies**
- Relies on mmdevapi unixlib type definitions and NTSTATUS conventions.

**Integration role**
- Shared declaration boundary used by both `alsa.c` (dispatch tables) and `alsamidi.c` (implementations), ensuring call signatures match exported unixlib slots.

**Risks**
- Header is thin but high-impact: signature drift would break unix-call ABI routing.

**Study notes**
- Treat as ABI glue; functional behavior lives almost entirely in `alsa.c`/`alsamidi.c`.

