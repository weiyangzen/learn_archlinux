# Research: sources/multimedia/pipewire/src/tools/pw-audioconvert.c

Source group: `group-025660-8fb8cd06a9e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/tools/dfffile.c`
- Purpose: Minimal DFF (DSD Interchange File Format) reader used for playback; parses `FRM8`/`PROP`/`DSD ` chunks and streams DSD payload bytes.
- Important symbols/config: `struct dff_file`, `struct dff_file_info`; chunk parser (`read_chunk`, `skip_chunk`, `read_PROP`, `read_FRM8`); `BLOCKSIZE`-based buffered reads; `bitrev[256]` for MSB/LSB bit-order conversion; `dff_file_read()` applies channel/interleave layout.
- Dependencies: C stdio/file APIs, SPA helpers (`spa_streq`, `SPA_MIN`, `SPA_ABS`), local API in `dfffile.h`.
- Integration role: Opened by `pw-cat` DSD path (`setup_dsdfile` fallback when DSF open fails) and used as frame source for PipeWire stream buffers.
- Risks: opens file in text mode (`"r"`); `read_FRM8()` ignores `read_PROP()` return value; no overflow check for `BLOCKSIZE * channels`; layout channel count trust can overrun source-channel assumptions; weak short-read/error differentiation (`-ENOSPC` on parse read failure).
- Study notes: DFF layout here assumes byte-level DSD stride/interleave; channel-type mapping is hardcoded for common channel counts only.

### `sources/multimedia/pipewire/src/tools/dfffile.h`
- Purpose: Public DFF reader interface and format/layout descriptors.
- Important symbols/config: `struct dff_file_info` (channel type/count/rate/bit order/samples/length/blocksize), `struct dff_layout` (interleave/channels/lsb), API: `dff_file_open/read/close`, `dff_layout_stride`.
- Dependencies: `<spa/utils/defs.h>` for types/macros.
- Integration role: Consumed by `pw-cat` DSD playback path.
- Risks: API does not encode validation invariants (e.g., layout channels <= file channels), so callers must be disciplined.
- Study notes: Mirrors DSF header API shape for interchangeable DSD handling.

### `sources/multimedia/pipewire/src/tools/dsffile.c`
- Purpose: DSF (DSD Stream File) reader; parses `DSD `, `fmt `, `data` chunks and streams channel-blocked DSD frames.
- Important symbols/config: `struct dsf_file`; little-endian parsers; `read_DSD/read_fmt/read_data`; overflow-checked buffer allocation via `spa_overflow_mul`; `dsf_file_read()` transforms from per-channel block layout to requested interleave and bit order.
- Dependencies: SPA string + overflow utilities, C stdio/file APIs, local `dsffile.h`.
- Integration role: Primary DSD reader in `pw-cat` (`setup_dsdfile` tries DSF first).
- Risks: text-mode open (`"r"`); `f_skip()` can infinite-loop if `fread()` returns 0 before bytes consumed; `read_data()` underflows if chunk size < 12; layout channel mismatch can cause out-of-bounds reads.
- Study notes: DSF path is more defensive than DFF on allocation (overflow guard present).

### `sources/multimedia/pipewire/src/tools/dsffile.h`
- Purpose: Public DSF reader API and metadata/layout structs.
- Important symbols/config: `struct dsf_file_info`, `struct dsf_layout`, `dsf_file_open/read/close`, `dsf_layout_stride`.
- Dependencies: SPA defs.
- Integration role: Used by `pw-cat` DSD playback.
- Risks: Same as DFF header: contract relies on caller to provide sane layout.
- Study notes: API parity with DFF simplifies shared DSD handling in callers.

### `sources/multimedia/pipewire/src/tools/meson.build`
- Purpose: Build manifest for PipeWire CLI/tools in `src/tools`.
- Important symbols/config: `tools_sources` list; conditional targets (`pw-top` with ncurses, `pw-cat` with sndfile, optional FFmpeg integration, `pw-avb-virtual` on Linux, `pw-reserve` with DBus); alias symlinks (`pw-play`, `pw-record`, `pw-dsdplay`, etc.).
- Dependencies: `pipewire_dep`, `mathlib`, `sndfile_dep`, optional FFmpeg deps, AVB module source set, `dbus_dep`.
- Integration role: Wires local helper sources (`midifile.c`, `midiclip.c`, `dfffile.c`, `dsffile.c`) into `pw-cat`; introduces standalone tools (`pw-audioconvert`, `pw-avb-virtual`, etc.).
- Risks: Feature matrix complexity can hide compile-path regressions when optional deps are absent.
- Study notes: `pw-cat` availability is explicitly guarded and summarized in Meson output.

### `sources/multimedia/pipewire/src/tools/midiclip.c`
- Purpose: Read/write custom `SMF2CLIP` MIDI clip stream (UMP-centric), including timing (`DCTPQ`/`DC`) and tempo flex events.
- Important symbols/config: `struct midi_clip`; header I/O (`read_header`, `write_headers`); packet scanner `next_packet`; event APIs `midi_clip_next_time/read_event/write_event`; constants `DEFAULT_TEMPO`, 10ns timing conversion.
- Dependencies: SPA UMP utils (`spa_ump_message_size`, `spa_ump_from_midi`), network byte order helpers, `midievent.h`.
- Integration role: Backend for `pw-cat` MIDI2 clip mode (`-c` / `pw-midi2play` / `pw-midi2record` paths).
- Risks: header validation checks only first 4 bytes of `"SMF2CLIP"`; text-mode file opens; weak malformed-input guarding in several decode paths.
- Study notes: Uses single-track model and absolute tick accumulation; timing conversion is micro-precision via floating arithmetic.

### `sources/multimedia/pipewire/src/tools/midiclip.h`
- Purpose: Public API for MIDI clip reader/writer.
- Important symbols/config: `struct midi_clip_info { format, division }`; open/close/time/read/write event functions.
- Dependencies: SPA defs and `midievent.h`.
- Integration role: Used directly by `pw-cat` MIDI2 clip setup and processing callbacks.
- Risks: API abstracts custom container details; caller must choose correct mode (`r`/`w`) and track assumptions.
- Study notes: Very small interface, mirrors `midifile.h` patterns.

### `sources/multimedia/pipewire/src/tools/midievent.c`
- Purpose: Human-readable dumping/pretty-printing of MIDI1 and UMP events for verbose/debug output.
- Important symbols/config: name tables (`controller_names`, `program_names`, keys); dump functions (`dump_event_midi1`, `dump_event_ump`, MIDI2 channel decoder); `midi_event_dump()`.
- Dependencies: SPA UMP utils, math (`pow`), `midievent.h`.
- Integration role: Called in `pw-cat` verbose MIDI/MIDI2 record/playback paths.
- Risks: assumes valid event sizes/content; malformed buffers can trigger out-of-bounds reads in formatter logic.
- Study notes: Debug-only path but functionally important for diagnostics and protocol inspection.

### `sources/multimedia/pipewire/src/tools/midievent.h`
- Purpose: Common MIDI event struct used across MIDI file/clip code and `pw-cat`.
- Important symbols/config: `struct midi_event` with `type` (`MIDI1`/`UMP`), timestamp (`sec`), payload, and parsed meta sub-structure.
- Dependencies: SPA defs.
- Integration role: Shared event contract between readers/writers (`midifile`, `midiclip`) and event dumper.
- Risks: raw pointers and external size fields require strict caller correctness.
- Study notes: Meta union currently only exposes tempo parse helper.

### `sources/multimedia/pipewire/src/tools/midifile.c`
- Purpose: Standard SMF MIDI file parser/writer (format 0 write path, multi-track read) with real-time conversion support.
- Important symbols/config: `struct midi_file`, per-track scheduler (`struct midi_track`), varlen encode/decode, running-status handling, tempo meta processing, UMP<->MIDI conversion in write/read paths.
- Dependencies: SPA UMP utils/string helpers, local `midifile.h`.
- Integration role: MIDI backend for `pw-cat` (`TYPE_MIDI`) playback/record and format conversion.
- Risks: text-mode file opens; fixed max 64 tracks; potential logic defects in some edge cases (e.g., sysex tail handling, error-code sign in `write_headers` path); uint32 tick math can wrap on very long timelines.
- Study notes: Core scheduling logic chooses earliest track tick and converts tick deltas to seconds with dynamic tempo updates.

### `sources/multimedia/pipewire/src/tools/midifile.h`
- Purpose: Public SMF MIDI reader/writer API.
- Important symbols/config: `struct midi_file_info { format, ntracks, division }`; open/close/time/read/write functions.
- Dependencies: SPA defs and `midievent.h`.
- Integration role: Directly used by `pw-cat` MIDI mode.
- Risks: Interface hides internal track limits/format-write restrictions; callers must handle errors for unsupported combinations.
- Study notes: Keeps the same shape as `midiclip.h` for interchangeable usage in `pw-cat`.

### `sources/multimedia/pipewire/src/tools/pw-audioconvert.c`
- Purpose: Offline file-to-file audio conversion tool using PipeWire’s `audio.convert` SPA node (rate/channels/layout/format transforms).
- Important symbols/config: CLI options (`-r/-f/-b/-c/--channel-map/-P`); `parse_channelmap`; `setup_convert_direction`; `do_filter` buffer/IO loop; input/output via libsndfile.
- Dependencies: PipeWire context/main loop + SPA node APIs + libsndfile.
- Integration role: Standalone conversion utility built when `sndfile` is available.
- Risks: stack VLAs sized from user-controlled block/channels can become large; text parsing uses `atoi`; extension-based container guessing is heuristic.
- Study notes: Conversion runs entirely in-process via one SPA node with explicit buffer and IO setup (no graph session orchestration).

### `sources/multimedia/pipewire/src/tools/pw-avb-virtual.c`
- Purpose: Creates virtual AVB source/sink nodes in PipeWire using AVB loopback transport (no physical AVB network required).
- Important symbols/config: `create_virtual_server`; options `--name`, `--remote`, `--milan`; AVB subsystem init (`mrp/adp/acmp/aecp/maap/...`), descriptor init, stream property updates and activation.
- Dependencies: PipeWire core/main loop + many AVB module internals (`module-avb/*`).
- Integration role: Developer/test tool for AVB graph presence and control-plane behavior.
- Risks: partial-init error cleanup is shallow (possible leaks of allocated AVB subobjects on failure path); relies on internal module APIs that may evolve.
- Study notes: Sets nodes as virtual (`PW_KEY_NODE_VIRTUAL=true`) and names them as `<prefix>.source|sink.<idx>`.

### `sources/multimedia/pipewire/src/tools/pw-cat.c`
- Purpose: Multi-mode playback/record CLI (`pw-cat` + aliases) for PCM, MIDI, MIDI2 clip, DSD (DSF/DFF), SysEx, and optional encoded streams via FFmpeg.
- Important symbols/config: `struct data` central runtime state; mode/data-type enums; `format_info` mapping table; `fill_fn` callback architecture; stream callbacks (`on_process`, state/io/param handlers); setup paths (`setup_sndfile`, `setup_midifile`, `setup_midiclip`, `setup_dsdfile`, `setup_raw`, optional `setup_encodedfile`).
- Dependencies: PipeWire stream APIs, SPA audio/control/json/tag helpers, libsndfile, optional FFmpeg, local MIDI/DSD helper modules.
- Integration role: Primary end-user tool; all helper readers (`midifile`, `midiclip`, `dsffile`, `dfffile`) are integrated here.
- Risks: very large surface area; some code paths show fragility (e.g., sysex file close flag handling, potential encoded-path precedence bug around `av_read_frame`, permissive channel-map parsing, mixed frame/byte semantics for encoded sample limits).
- Study notes: Program-name-based mode priming (via symlink aliases) is central to UX and explains Meson alias targets.

### `sources/multimedia/pipewire/src/tools/pw-cli.c`
- Purpose: Interactive/non-interactive PipeWire control shell for connecting remotes, inspecting globals, creating/destroying objects/links, setting params/permissions, and monitoring events.
- Important symbols/config: command registry (`command_list`), object model (`remote_data/global/proxy_data/class`), dynamic binding by interface type, parse/dispatch loop, optional readline completion.
- Dependencies: PipeWire impl and extension APIs, SPA pod/json/debug utilities, optional readline.
- Integration role: Operational/debug admin tool for live graph/service management.
- Risks: large stateful code with many manual allocations; some update handlers duplicate strings without obvious prior free on repeated updates (leak risk); command argument parsing is mostly `atoi`/string-based and tolerant of malformed input.
- Study notes: Strongly event-driven; `monitor` mode exposes incremental info changes beyond one-shot command execution.

### `sources/multimedia/pipewire/src/tools/pw-config.c`
- Purpose: PipeWire config inspection/assembly tool (`paths`, `list`, `merge`) with optional formatting controls.
- Important symbols/config: defaults (`pipewire.conf`), options for recurse/newline/colors/SPA output, section iterators (`section_for_each`), merge/list callbacks.
- Dependencies: PipeWire config/property APIs (`pw_conf_*`, `pw_properties_*`) and SPA JSON helpers.
- Integration role: Diagnostics/automation around resolved config state and section materialization.
- Risks: callbacks silently ignore some malformed section payloads; merge output behavior differs for arrays vs objects and depends on synthetic keys/order.
- Study notes: `config.ext` handling means section queries can include extension-specific overlays automatically.

### `sources/multimedia/pipewire/src/tools/pw-container.c`
- Purpose: Creates a restricted PipeWire security context with a temporary UNIX socket and optionally runs an application inside it.
- Important symbols/config: default properties (`PW_KEY_SEC_ENGINE=org.flatpak`, `PW_KEY_ACCESS=restricted`), registry discovery of `SecurityContext`, async `pw_security_context_create`, temp socket + `PIPEWIRE_REMOTE` export.
- Dependencies: PipeWire security-context extension, UNIX socket/process APIs (`socket`, `bind`, `listen`, `fork`, `execvp`).
- Integration role: Isolation/containment utility for scoped PipeWire access testing or launching sandboxed clients.
- Risks: several error paths can leak file descriptors/resources; runtime relies on server exposing security-context interface.
- Study notes: Works by creating a new remote endpoint rather than mutating existing client permissions in-place.

