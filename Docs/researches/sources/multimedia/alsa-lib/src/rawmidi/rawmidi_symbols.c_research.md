# Research: sources/multimedia/alsa-lib/src/rawmidi/rawmidi_symbols.c

Source group: `group-022905-eb2eb592bba5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/alsa-lib/src/rawmidi/Makefile.am](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-lib/src/rawmidi/Makefile.am)
- Purpose: build the internal `librawmidi.la` convenience library for ALSA raw MIDI/UMP support.
- Important symbols/config: `EXTRA_LTLIBRARIES=librawmidi.la`; core sources are `rawmidi.c`, `rawmidi_hw.c`, `rawmidi_symbols.c`, `ump.c`; `rawmidi_virt.c` is conditional on `BUILD_SEQ`.
- Dependencies: include path via `AM_CPPFLAGS=-I$(top_srcdir)/include`; virtual backend depends on sequencer build option.
- Integration role: this Makefile is the composition point that decides whether virtual sequencer rawmidi support is compiled in.
- Risks: behavior/API availability differs by `BUILD_SEQ` (virtual plugin absent when disabled).
- Study notes: track `BUILD_SEQ` in distro/build configs when debugging missing `"virtual"` rawmidi type.

## [sources/multimedia/alsa-lib/src/rawmidi/rawmidi.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-lib/src/rawmidi/rawmidi.c)
- Purpose: public RawMIDI API layer (open/close/read/write/poll/params/status) plus config-driven backend dispatch.
- Important symbols/config:
  - Open path: `snd_rawmidi_open*()` -> config lookup -> `snd_rawmidi_open_conf()` -> dynamic `open_func` (`_snd_rawmidi_${type}_open`).
  - Core handle ops are delegated through `snd_rawmidi_t::ops`.
  - Read-mode/timestamp controls: `snd_rawmidi_params_set_read_mode`, `snd_rawmidi_params_set_clock_type`, `snd_rawmidi_tread`.
  - Internal UMP hooks: `_snd_rawmidi_ump_endpoint_info`, `_snd_rawmidi_ump_block_info`.
- Dependencies: ALSA config system (`snd_config_*`), dl symbol cache (`snd_dlobj_cache_get2/put`), UCM helper path, backend ops from `rawmidi_local.h`.
- Integration role: stable API façade that normalizes backend differences (hw/virtual/UMP) and caches negotiated params in `snd_rawmidi_t`.
- Risks:
  - Extensive `assert()` use means programmer misuse can abort in assert-enabled builds.
  - Timestamp framing read truncates requested size to framing record multiple; callers must handle short reads.
  - Capability/version gating (`SNDRV_PROTOCOL_VERSION(2,0,2)`) can return `-ENOTSUP` depending on kernel/backend.
- Study notes: this file is the best entry point for API semantics; backend-specific behavior lives behind `ops`.

## [sources/multimedia/alsa-lib/src/rawmidi/rawmidi_hw.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-lib/src/rawmidi/rawmidi_hw.c)
- Purpose: hardware backend implementing `snd_rawmidi_ops_t` via device nodes and ioctls.
- Important symbols/config:
  - Device templates: `midiC%iD%i` and UMP `umpC%iD%i`.
  - Internal mode bit `_SND_RAWMIDI_OPEN_UMP` selects UMP node path.
  - Protocol checks: rejects incompatible versions; negotiates user protocol for `>= 2.0.2`.
  - Timestamped read path: `snd_rawmidi_hw_tread()` + `read_from_ts_buf()` parse `snd_rawmidi_framing_tstamp`.
- Dependencies: kernel rawmidi/UMP ioctls, `snd_ctl_*` control interface, POSIX `open/read/write/fcntl/ioctl`.
- Integration role: concrete implementation for `type=hw` plugin; shared `fd`/private state can back both input and output handles.
- Risks:
  - Subdevice selection retries (`__again`) capped; can fail with `-EBUSY` under contention.
  - Timestamp framing parser is stateful; malformed frame metadata returns `-EINVAL`.
  - Uses fixed-size filename buffer with `sprintf`; format is bounded by integers but still a maintenance hotspot.
- Study notes: if timestamp read or UMP endpoint/block queries fail, inspect protocol version and ioctl support first.

## [sources/multimedia/alsa-lib/src/rawmidi/rawmidi_local.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-lib/src/rawmidi/rawmidi_local.h)
- Purpose: private ABI between generic rawmidi layer and backend plugins.
- Important symbols/config:
  - `snd_rawmidi_ops_t` vtable contract (`close/nonblock/info/params/status/drop/drain/read/write/tread/ump_*`).
  - Internal handle layout `struct _snd_rawmidi` (name/type/stream/mode/version/poll fd/ops/private state/cached params).
  - Internal mode flag `_SND_RAWMIDI_OPEN_UMP`.
- Dependencies: internal ALSA headers (`local.h`), backend implementations (`rawmidi_hw.c`, `rawmidi_virt.c`).
- Integration role: central extension seam; all backends must satisfy this function table.
- Risks: private struct coupling means backend and core must remain in lockstep across internal changes.
- Study notes: use this header to map any public API call in `rawmidi.c` to backend method requirements.

## [sources/multimedia/alsa-lib/src/rawmidi/rawmidi_symbols.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-lib/src/rawmidi/rawmidi_symbols.c)
- Purpose: static-link symbol retention for rawmidi backend open functions when not building PIC.
- Important symbols/config: `_snd_module_rawmidi_hw`, optional `_snd_module_rawmidi_virt`, array `snd_rawmidi_open_objects`, function `snd_rawmidi_open_symbols()`.
- Dependencies: compile-time `BUILD_SEQ`, `PIC` macro behavior.
- Integration role: supports `snd_rawmidi_open_conf()` static-link path by forcing backend symbols to be reachable.
- Risks: if a backend symbol is omitted here in non-PIC static builds, dynamic lookup/open can fail.
- Study notes: relevant mainly for static/embedded builds, not typical shared-library runtime.

## [sources/multimedia/alsa-lib/src/rawmidi/rawmidi_virt.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-lib/src/rawmidi/rawmidi_virt.c)
- Purpose: virtual rawmidi backend implemented on top of ALSA sequencer ports/events.
- Important symbols/config:
  - Private state `snd_rawmidi_virtual_t` tracks seq handle/port, MIDI encoder/decoder, pending output, buffered input fragments.
  - Open config parser `_snd_rawmidi_virtual_open()` supports `slave` and `merge` options.
  - I/O path converts bytes <-> sequencer events via `snd_midi_event_encode/decode`.
- Dependencies: sequencer API (`seq.h`), MIDI event codec (`seq_midi_event.h`), sequencer port caps/streams.
- Integration role: provides `type=virtual` plugin for app-level virtual MIDI endpoints without hardware rawmidi nodes.
- Risks:
  - `info()` returns placeholder values (`FIXME` comments), so metadata is not hardware-like.
  - No `tread`/UMP ops in this backend; timestamp-mode/UMP-specific calls are unsupported.
  - Partial buffering/pending event logic can surface `-EAGAIN` semantics that differ from hw timing.
- Study notes: useful for routing/testing; less suitable when callers require accurate hardware identifiers or advanced framing features.

## [sources/multimedia/alsa-lib/src/rawmidi/ump.c](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-lib/src/rawmidi/ump.c)
- Purpose: MIDI 2.0 UMP API layer built as a wrapper around RawMIDI handles.
- Important symbols/config:
  - Open path `snd_ump_open()` sets `_SND_RAWMIDI_OPEN_UMP`, then validates `SNDRV_RAWMIDI_INFO_UMP`.
  - API largely forwards to rawmidi equivalents (`*_params`, `*_status`, poll, drop/drain, read/write/tread).
  - Endpoint/block info object helpers (alloc/free/get/set/copy/clear) and ioctl bridge calls.
  - Utility functions: `snd_ump_msg_sysex_expand()` and `snd_ump_packet_length()`.
- Dependencies: rawmidi core internals (`_snd_rawmidi_ump_*`), UMP headers (`ump.h`, `ump_msg.h`), symbol-version macros for ABI compatibility.
- Integration role: compatibility-preserving extension that reuses rawmidi transport while exposing UMP-specific metadata/tools.
- Risks:
  - Direction guards (`is_input`) enforce API correctness; misuse returns `-EINVAL`.
  - SysEx expansion intentionally skips unsupported/invalid packet forms (returns 0), so callers must treat 0 as “not completed/ignored” not success with data.
  - UMP endpoint/block info availability still depends on backend/kernel protocol support.
- Study notes: this is the main user-space bridge from legacy rawmidi abstractions to MIDI 2.0 packet workflows.

## [sources/multimedia/alsa-lib/src/rawmidi/ump_local.h](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-lib/src/rawmidi/ump_local.h)
- Purpose: private UMP handle definition for internal implementation files.
- Important symbols/config: `struct _snd_ump { snd_rawmidi_t *rawmidi; unsigned int flags; int is_input; }`.
- Dependencies: public UMP/rawmidi headers (`rawmidi.h`, `ump.h`, `ump_msg.h`).
- Integration role: minimal state wrapper allowing UMP APIs to piggyback on rawmidi transport/ops.
- Risks: tiny wrapper means most behavior/risk is inherited from rawmidi backend correctness.
- Study notes: confirms UMP is not a separate transport stack here; it is an API/typing layer over rawmidi.

