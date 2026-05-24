# Research: sources/multimedia/alsa-utils/seq/aplaymidi2/arecordmidi2.1

Source group: `group-023240-4489958d2911`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/seq/aplaymidi2/Makefile.am`
- **Purpose**: Automake fragment for building/installing MIDI 2 sequencer tools and man pages in this subdir.
- **Important symbols/config**:  
  - `AM_CPPFLAGS = -I$(top_srcdir)/include` ensures shared project headers resolve.  
  - `bin_PROGRAMS = aplaymidi2 arecordmidi2` declares two executables.  
  - `man_MANS` and `EXTRA_DIST` package/install corresponding man pages.
- **Dependencies**: Autotools (`automake`), top-level include directory layout.
- **Integration role**: Wires this feature set into overall `alsa-utils` build/install artifacts.
- **Risks**: Minimal; drift risk if binary names/man pages change without updating these lists.
- **Study notes**: Good index file to confirm what this module contributes to final packages.

### `sources/multimedia/alsa-utils/seq/aplaymidi2/aplaymidi2.1`
- **Purpose**: User-facing contract for `aplaymidi2` (play MIDI Clip files via ALSA sequencer).
- **Important behavior/config**:
  - Requires output ports via `-p` or fallback env `ALSA_OUTPUT_PORTS`.
  - Describes selective UMP handling by default vs `--passall`.
  - Documents textual Flex Data printing and `--silent`.
- **Dependencies**: ALSA sequencer routing semantics, UMP/MIDI Clip format expectations.
- **Integration role**: Defines CLI/API behavior that `aplaymidi2.c` implements; compatibility note with `pmidi`.
- **Risks**: If implementation support changes (supported UMP/meta types), man page can become stale.
- **Study notes**: Read together with `play_midi()` switch logic to validate documentation fidelity.

### `sources/multimedia/alsa-utils/seq/aplaymidi2/aplaymidi2.c`
- **Purpose**: MIDI Clip file player for ALSA sequencer with UMP-aware routing, timing, and limited control/meta interpretation.
- **Important symbols/config**:
  - Global runtime state: `seq`, `ports[16]`, `queue`, `end_delay`, `silent`, `passall`, tempo/tick state.
  - Input parsing: `parse_ports()`, env fallback `ALSA_OUTPUT_PORTS`.
  - File format checks: `"SMF2CLIP"` header via `verify_file_header()`, big-endian word reads.
  - Event handling core: `play_midi()` interprets Utility (`DCTPQ`, `DC`), Flex (`Set Tempo`, metadata text), Stream (`Start/End Clip`), plus channel/data UMP forwarding.
  - Group-to-port mapping in `send_ump()`: UMP group index selects destination port; fallback to first port.
- **Dependencies**:
  - ALSA sequencer API (`snd_seq_*`), UMP message structs/helpers (`alsa/ump_msg.h`), endian helpers, POSIX I/O/getopt/sleep.
- **Integration role**:
  - Consumer side of the recorded/encoded MIDI Clip format (pairs with `arecordmidi2`).
  - Uses ALSA queue tempo/tick scheduling to preserve clip timing.
- **Risks**:
  - Fixed max destination ports (`16`) hard-fails beyond that.
  - `atoi()` for delay lacks robust validation (invalid strings map to 0).
  - Metadata text accumulation in `show_text()` truncates beyond 255 bytes.
  - `set_dctpq()` error message prints queue id, not ALSA error code (weaker diagnostics).
- **Study notes**:
  - `passall` materially changes semantics: events can be both forwarded raw and internally consumed depending on type path.
  - Tempo-base compatibility branch (`10` vs `1000`) is central for kernels/ALSA variants.

### `sources/multimedia/alsa-utils/seq/aplaymidi2/arecordmidi2.1`
- **Purpose**: User manual for recording ALSA sequencer input into MIDI Clip format.
- **Important behavior/config**:
  - Supports explicit source ports or passive 16-group endpoint mode.
  - Recording control: Ctrl+C, optional interactive start/stop (`-r`), event-count stop (`-n`).
  - Musical setup options (`--bpm`, `--ticks`, `--timesig`, `--ump`) and metadata/profile injection options.
- **Dependencies**: ALSA sequencer connection model, UMP profile/meta concepts.
- **Integration role**: Specifies command behavior mirrored by `arecordmidi2.c`; complements `aplaymidi2(1)`.
- **Risks**: Large option surface; documentation drift likely if metadata/status handling evolves.
- **Study notes**: The “record to stdout implies silent” rule is important for pipeline/script usage.

### `sources/multimedia/alsa-utils/seq/aplaymidi2/arecordmidi2.c`
- **Purpose**: Records UMP sequencer events into MIDI Clip file structure, including setup/control/meta packets.
- **Important symbols/config**:
  - Global capture config: `midi_version`, `beats`, `ticks`, time signature, `profile_ump_file`, metadata arrays.
  - Dynamic source list: `ports` via realloc in `parse_ports()`.
  - UMP endpoint creation: `create_ump_client()` creates endpoint + per-group function blocks; enables timestamping tied to queue.
  - File writer primitives: `write_dcs`, `write_dctpq`, `write_start_clip`, `write_tempo`, `write_time_sig`, `write_end_clip`.
  - Event pipeline: poll ALSA (and stdin in interactive mode), `record_event()` filters tick+UMP on target queue, delta-time encoding via DC messages.
- **Dependencies**:
  - ALSA sequencer + UMP endpoint/block APIs, POSIX poll/signals, endian conversion.
- **Integration role**:
  - Producer side for files consumed by `aplaymidi2`.
  - Encodes clip header/configuration (`SMF2CLIP`, profiles, metadata) before event stream.
- **Risks**:
  - `time_signature()` validates range but not power-of-two denominator despite man-page claim.
  - Help text contains duplicated `--publisher` lines (doc quality issue).
  - Uses `atoi()` for several numeric args (less strict than `arg_parse_decimal_num` used for `-n`).
  - `write_profiles()` copies raw packets without semantic validation beyond packet framing.
- **Study notes**:
  - Interactive mode deliberately discards pre-start events by gating writes on `start`.
  - Metadata encoding chunks text into 12-byte Flex Data payload segments with START/CONTINUE/END/SINGLE framing.

