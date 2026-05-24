# Research: sources/multimedia/alsa-utils/seq/aplaymidi/arecordmidi.c

Source group: `group-023239-8f6f979e847c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/seq/aplaymidi/Makefile.am`
- **Purpose:** Build/install metadata for the `seq/aplaymidi` submodule.
- **Important symbols/configuration:** `AM_CPPFLAGS` adds `$(top_srcdir)/include`; `bin_PROGRAMS` defines two binaries (`aplaymidi`, `arecordmidi`); `man_MANS` installs both manpages; `EXTRA_DIST` ensures manpages are distributed in release tarballs.
- **Dependencies:** Automake + top-level include tree from alsa-utils.
- **Integration role:** Declares this directory as a paired playback/recording MIDI utility unit in the broader alsa-utils build graph.
- **Risks:** Minimal logic here; risk is mostly packaging drift if source/manpage names diverge from actual binaries.
- **Study notes:** Good entry point to map artifacts to code files before deep source analysis.

## `sources/multimedia/alsa-utils/seq/aplaymidi/aplaymidi.1`
- **Purpose:** CLI contract for MIDI playback utility.
- **Important symbols/configuration:** Core options `--port`, `--delay`, `--list`, `--ump`; compatibility fallback via `ALSA_OUTPUT_PORTS`; documents UMP support as MIDI 1 only.
- **Dependencies:** ALSA sequencer destination ports and SMF inputs.
- **Integration role:** User-facing behavioral spec corresponding to `aplaymidi.c` option parsing and runtime flow.
- **Risks:** Manpage explicitly notes unsupported “Port Name” meta events; users may expect broader SMF meta handling than implemented.
- **Study notes:** Use this as expected-behavior baseline when checking parser/event mapping paths in C code.

## `sources/multimedia/alsa-utils/seq/aplaymidi/aplaymidi.c`
- **Purpose:** Parse SMF/RIFF MIDI files, schedule ALSA sequencer events, and play to selected ports, with optional UMP output mode.
- **Important symbols/configuration:**  
  `struct event`/`struct track` linked-list event store; global runtime state (`seq`, `ports`, `queue`, `ump_mode`, `end_delay`); `MIDI_BYTES_PER_SEC` throttling constant for large sysex; `OPTIONS` + getopt table define CLI surface.
- **Dependencies:** ALSA sequencer API (`snd_seq_*`), UMP helpers (`alsa/ump_msg.h`), standard C I/O/parsing, `version.h` from project.
- **Integration role:** Sequencer playback endpoint in alsa-utils MIDI toolchain; complements `arecordmidi` by consuming generated or external SMF streams.
- **Risks:**  
  Manual binary parsing and linked-list allocation increase malformed-file edge-case risk despite many checks.  
  Sysex chunk pacing/sleep-based throttling may affect timing fidelity for heavy sysex streams.  
  `atoi`-based numeric parsing is permissive and weak on validation detail.  
  UMP mode only supports MIDI 1 translation subset; unsupported events fall back/skip behavior may surprise users.
- **Study notes:**  
  Key flow is `main -> read_id/read_smf|read_riff -> read_track -> play_midi`.  
  Track merge scheduler picks minimum next tick across per-track cursors.  
  Tempo handling differs between PPQ and SMPTE emulation; review queue tempo conversion logic for correctness under SMPTE files.

## `sources/multimedia/alsa-utils/seq/aplaymidi/arecordmidi.1`
- **Purpose:** CLI contract for recording ALSA sequencer input into Standard MIDI Files.
- **Important symbols/configuration:** Port selection, BPM/SMPTE/ticks timing modes, channel splitting, metronome output port, time signature controls.
- **Dependencies:** ALSA sequencer readable/subscribable ports and writable output path.
- **Integration role:** User-facing spec for recorder behavior implemented in `arecordmidi.c`.
- **Risks:** Option set is large; timing-mode interactions (`--bpm` vs `--fps`/`--ticks`) can confuse users if not validated clearly.
- **Study notes:** Useful checklist for validating that all documented options are still supported and semantically consistent in code.

## `sources/multimedia/alsa-utils/seq/aplaymidi/arecordmidi.c`
- **Purpose:** Subscribe to ALSA input ports, capture timestamped MIDI events, encode SMF tracks, and write `.mid` output; optional metronome generation and fixed-event-count termination.
- **Important symbols/configuration:**  
  `struct smf_track` buffered track encoder with running-status state; `TRACKS_PER_PORT` (timing/sysex + 16 channels in split mode); timing globals (`beats`, `frames`, `ticks`, `smpte_timing`); metronome/time-signature globals; `num_events` termination option.
- **Dependencies:** ALSA sequencer queue/ports/poll input APIs, C stdlib/stdio/signal/poll, project headers (`aconfig.h`, `version.h`).
- **Integration role:** Recording counterpart to `aplaymidi`; produces SMF artifacts that can be replayed by ALSA or external MIDI tools.
- **Risks:**  
  Event serialization is manual; correctness depends on many per-event encoders and running-status state transitions.  
  Channel split track indexing is subtle and can hide routing mistakes.  
  Uses `atoi` for most numeric options (except `num-events`), so invalid numeric text may degrade to weak errors.  
  Minor UX/maintenance issues: typo in user message (“Pleast”), legacy `--dump` still accepted with warning.
- **Study notes:**  
  Core pipeline is `init_* -> queue/ports/connect -> poll loop -> record_event -> finish_tracks -> write_file`.  
  Inspect `record_event` for mapping coverage and controller special cases (`CONTROL14`, `REGPARAM`, `NONREGPARAM`).  
  SMF header/type selection in `write_file` depends on count of `used` tracks, not allocated tracks.

