# Research: sources/gaming/wine/libs/fluidsynth/src/midi/fluid_midi_router.h

Source group: `group-020049-b0d39131f814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/fluidsynth/src/midi/fluid_midi.c`

- **Purpose**
  - Core MIDI engine implementation: SMF file parsing, track/event storage, playlist-based player scheduling, tempo/seek/loop handling, and a byte-stream MIDI parser for live input.
- **Important symbols / configuration**
  - File detection/loading: `fluid_is_midifile`, `fluid_file_read_full`, `new_fluid_midi_file`, `fluid_midi_file_read_mthd`.
  - Track/event parse pipeline: `fluid_midi_file_load_tracks` -> `fluid_midi_file_read_track` -> `fluid_midi_file_read_event`.
  - Event model: `new_fluid_midi_event`, `delete_fluid_midi_event`, `fluid_midi_event_set_sysex/_text/_lyrics`.
  - Player lifecycle: `new_fluid_player`, `fluid_player_play/stop/join/reset`, `fluid_player_callback`.
  - Tempo control: `fluid_player_set_tempo`, `fluid_player_update_tempo`, legacy `set_bpm`/`set_midi_tempo`.
  - Settings keys: `player.timing-source` (`sample`/`system`), `player.reset-synth` (0/1).
- **Dependencies**
  - Internal modules: `fluid_sys.h`, `fluid_synth.h`, `fluid_settings.h`, and `fluid_midi.h` types/constants.
  - Uses FluidSynth abstractions/macros for alloc/log/atomics/timers/list management and synth callback dispatch.
- **Integration role**
  - Bridges MIDI sources (disk, memory buffer, live stream bytes) to synth-facing MIDI event callbacks.
  - Maintains sequencing state across tracks and drives event timing via either system timer or sample timer.
  - Handles end-of-song behavior, channel mute/all-notes-off cleanup, and optional synth reset between songs.
- **Risks / edge cases**
  - Only MIDI format 0/1 supported; SMPTE timing rejected.
  - Parsing is strict in several places (varlen max 4 bytes, malformed meta lengths fail load).
  - Memory ownership is mixed (borrowed file buffer in `fluid_midi_file`, owned copies in playlist); incorrect future edits could leak/free wrongly.
  - Some state is atomic, some is not; callback-thread assumptions are important for safe concurrent control.
  - `fluid_midi_parser_parse` intentionally limited (`FLUID_MIDI_PARSER_MAX_DATA_SIZE`), so very large SYSEX in live stream is truncated/discarded.
- **Study notes**
  - Start from `fluid_player_callback` to understand runtime flow, then backtrack into track/event structures.
  - Distinguish clearly between SMF meta parsing path and live MIDI byte parser path.
  - Pay attention to `dtime` accumulation/reset semantics; timing correctness depends on this.

## `sources/gaming/wine/libs/fluidsynth/src/midi/fluid_midi.h`

- **Purpose**
  - Public/internal MIDI subsystem declarations: constants, enums, core structs, and function prototypes used by parser/player/router code.
- **Important symbols / configuration**
  - Limits: `MAX_NUMBER_OF_TRACKS` (128), `MAX_NUMBER_OF_CHANNELS` (16), `FLUID_MIDI_PARSER_MAX_DATA_SIZE` (1024).
  - MIDI domains: event/status enums (`NOTE_ON`, `MIDI_SYSEX`, meta events), CC enums (e.g., `ALL_SOUND_OFF`, `ALL_NOTES_OFF`), RPN and SYSEX IDs.
  - Core data types: `fluid_midi_event_t`, `fluid_track_t`, `fluid_playlist_item`, `fluid_player_t`, `fluid_midi_file`, `fluid_midi_parser_t`.
  - Tempo bounds: `MIN_TEMPO_VALUE`, `MAX_TEMPO_VALUE`, multiplier bounds.
  - Player grace constant: `FLUID_PLAYER_STOP_GRACE_MS`.
- **Dependencies**
  - Depends on private/core headers: `fluidsynth_priv.h`, `fluid_sys.h`, `fluid_list.h`.
- **Integration role**
  - Defines the ABI contract shared across MIDI source parsing, routing, sequencing, timers, and synth callback dispatch.
  - Encodes ownership conventions in struct fields/comments (notably `fluid_playlist_item` and `fluid_midi_event_t::paramptr`).
- **Risks / edge cases**
  - Many fields are public struct members, so invariant enforcement depends on disciplined use by C callers.
  - `fluid_midi_event_t` reuses `param1/param2` for multiple meanings (MIDI params vs pointer size/dynamic flag), which is compact but error-prone.
- **Study notes**
  - Treat this header as the canonical map for semantic meaning of status/meta/control constants.
  - Cross-check any event handling code against these enum values before changing parser logic.

## `sources/gaming/wine/libs/fluidsynth/src/midi/fluid_midi_router.h`

- **Purpose**
  - Thin router header wrapper; currently just include aggregation and include guard.
- **Important symbols / configuration**
  - No router-specific structs/functions declared in this snippet.
  - Pulls in `fluidsynth_priv.h`, `fluid_midi.h`, `fluid_sys.h`.
- **Dependencies**
  - Entirely dependency-facing; no implementation content.
- **Integration role**
  - Likely serves as a stable include point for MIDI router implementation units elsewhere.
- **Risks / edge cases**
  - Minimal direct risk here; functional behavior depends on corresponding `.c`/other headers not shown.
- **Study notes**
  - To understand routing rules/transform pipeline, inspect the router implementation source; this header alone is not informative beyond dependency wiring.

