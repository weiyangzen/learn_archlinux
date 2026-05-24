# Research: sources/gaming/wine/dlls/wineoss.drv/midipatch.c

Source group: `group-019751-d63f73c8cd75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wineoss.drv/Makefile.in`
- **Purpose:** Build config for Wine’s OSS unixlib backend (`wineoss.so`).
- **Important symbols/configuration:** `UNIXLIB = wineoss.so`; links `$(OSS4_LIBS)` and `$(PTHREAD_LIBS)`; uses `$(OSS4_CFLAGS)`; source set is `midipatch.c`, `oss.c`, `ossmidi.c`.
- **Dependencies:** OSS4 headers/libs and pthreads at build/link time.
- **Integration role:** Defines the module boundary for OSS audio+MIDI implementation used by Wine’s driver layer.
- **Risks:** Build portability depends on OSS4 detection/macros; missing OSS4 toolchain disables this backend.
- **Study notes:** This file is the quickest map of compilation units and external linkage requirements.

## `sources/gaming/wine/dlls/wineoss.drv/midipatch.c`
- **Purpose:** Static FM synth patch bank data for General MIDI instruments and drums.
- **Important symbols/configuration:** `NOT_DEFINED` macro (16 zero bytes); `midiFMInstrumentPatches[128*16]`; `midiFMDrumsPatches[16*128]`.
- **Dependencies:** No runtime calls here; consumed by MIDI FM loader in `ossmidi.c`.
- **Integration role:** Provides raw 16-byte-per-patch operator data written to OSS FM synth via `sbi_instrument`.
- **Risks:** Large portions of drum map are `NOT_DEFINED`; sonic fidelity is legacy/hardcoded; table-size assumptions must stay exact (16-byte stride).
- **Study notes:** Correlate with `midi_out_fm_load()` and OSS `FM_PATCH` handling to understand how GM program numbers map to FM patches.

## `sources/gaming/wine/dlls/wineoss.drv/oss.c`
- **Purpose:** Core OSS audio backend for Wine (endpoint discovery, stream lifecycle, render/capture buffering, timing, aux mixer bridge, unixlib dispatch).
- **Important symbols/configuration:**  
  - `struct oss_stream` state model (format, fd, ring buffer accounting, timer/event, mutex).  
  - `def_period`/`min_period`; `muldiv()`; `get_oss_format()` and `setup_oss_device()`.  
  - Endpoint enumeration: `oss_test_connect()`, `oss_get_endpoint_ids()`, default-device probing via `/dev/dsp` + `SNDCTL_ENGINEINFO`.  
  - Stream APIs: `oss_create_stream`, `oss_start/stop/reset`, `oss_get/release_render_buffer`, `oss_get/release_capture_buffer`, position/padding/latency methods.  
  - Dispatch tables: `__wine_unix_call_funcs[]` and (on `_WIN64`) `__wine_unix_call_wow64_funcs[]`.
- **Dependencies:** OSS ioctls (`/dev/mixer`, `/dev/dsp`, `/dev/*` audio nodes, `sys/soundcard.h`), pthread mutexes, Wine NT APIs (`NtAllocateVirtualMemory`, `NtDelayExecution`, `NtQueryPerformanceCounter`, etc.), mmdevapi unixlib ABI.
- **Integration role:** Main unix-side implementation of Wine mmdevapi-style calls; also routes MIDI/AUX calls to `ossmidi.c` entry points.
- **Risks:**  
  - Several operations are intentionally stubbed (`oss_not_implemented`, `oss_get_prop_value` returns `E_NOTIMPL`, limited volume handling).  
  - Timer-loop + nonblocking OSS I/O behavior can vary by driver quality; many defensive fallbacks return `S_FALSE`/`E_FAIL`.  
  - Channel mask and format negotiation are heuristic for buggy OSS drivers.
- **Study notes:** Start from dispatch arrays to map function index -> behavior; then trace ring-buffer invariants (`held_frames`, `in_oss_frames`, `lcl_offs_frames`) for render/capture correctness.

## `sources/gaming/wine/dlls/wineoss.drv/ossmidi.c`
- **Purpose:** OSS MIDI backend implementing MIDI out/in device enumeration, FM synth playback, raw MIDI port output, capture thread, and callback notification plumbing.
- **Important symbols/configuration:**  
  - Device models: `struct midi_dest`, `struct midi_src`; global `dests/srcs`, `num_dests/num_srcs`, `seq_refs`.  
  - Notification ring buffer (`notify_*`, `notify_context`) with condvars.  
  - Sequencer open/close refcounting: `seq_open()` / `seq_close()` (`MIDIDEV` env or `/dev/sequencer`).  
  - Init/enumeration: `oss_midi_init()` via `SNDCTL_SEQ_NRSYNTHS`, `SNDCTL_SEQ_NRMIDIS`, `SNDCTL_SYNTH_INFO`, `SNDCTL_MIDI_INFO`.  
  - FM path: `midi_out_fm_load()`, `midi_out_fm_reset()`, `midi_out_fm_data()` voice/channel state machine (`sFMextra`, `sVoice`, `sChannel`).  
  - Port path: `midi_out_port_data()` and SysEx handling in `midi_out_long_data()`.  
  - Input path: polling thread `rec_thread_proc()`, parser `handle_midi_data()`, queue/prepare/unprepare/reset for `MIDIHDR`.  
  - WOW64 adapters for MIDI open/header/notify marshalling.
- **Dependencies:** OSS sequencer API/macros (`SEQ_*`, `SEQ_DEFINEBUF`), pthreads/poll/pipe, Wine types and callback messaging semantics from `mmddk`.
- **Integration role:** Supplies `oss_midi_*` functions invoked from `oss.c` unixlib entry table; also provides notify-wait channel used to deliver async MIDI callbacks.
- **Risks:**  
  - Legacy sequencer buffering (`SEQ_DEFINEBUF`, global buffer) is explicitly marked non-reentrant.  
  - Many behavior notes are `FIXME` (partial feature parity, SysEx assumptions, limited capability modeling).  
  - Multi-threaded ownership of MIDIHDR in WOW64 path is subtle (allocation/free tied to notifications).
- **Study notes:** For behavior analysis, follow message dispatchers `oss_midi_out_message()` / `oss_midi_in_message()` first, then drill into FM vs MIDIPORT paths.

## `sources/gaming/wine/dlls/wineoss.drv/unixlib.h`
- **Purpose:** Local unixlib interface header tying OSS driver code to shared mmdevapi unixlib ABI and MIDI entry-point declarations.
- **Important symbols/configuration:** Includes `../mmdevapi/unixlib.h`; declares `oss_midi_release`, `oss_midi_out_message`, `oss_midi_in_message`, `oss_midi_notify_wait`, plus WOW64 MIDI variants under `_WIN64`.
- **Dependencies:** Shared structs/enums/call-index contract from `mmdevapi/unixlib.h`.
- **Integration role:** Contract layer between `oss.c` dispatch tables and `ossmidi.c` implementations.
- **Risks:** ABI mismatch risk if shared unixlib definitions change without synchronized updates.
- **Study notes:** Use this header to anchor cross-file call graph for MIDI-related unixlib entries.

