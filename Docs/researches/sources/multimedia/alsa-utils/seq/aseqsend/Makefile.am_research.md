# Research: sources/multimedia/alsa-utils/seq/aseqsend/Makefile.am

Source group: `group-023243-42385e7d59f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/seq/aseqsend/Makefile.am`

- **Purpose**: Automake definition for building and installing the `aseqsend` utility and its man page.
- **Important symbols/configuration**:
  - `AM_CPPFLAGS = -I$(top_srcdir)/include`: adds project-level include path.
  - `bin_PROGRAMS = aseqsend`: declares one executable target.
  - `man_MANS = aseqsend.1`: installs manual page.
  - `EXTRA_DIST = aseqsend.1`: ensures man page is included in distribution tarballs.
- **Dependencies**: Relies on top-level build system conventions (`top_srcdir`, automake install variables).
- **Integration role**: Wires this subcomponent into ALSA-utils build/install packaging flow.
- **Risks**:
  - No explicit source list here (likely inferred elsewhere); if automake defaults are changed, build wiring could break.
- **Study notes**:
  - Confirm where `aseqsend.c` is bound to target (implicit `aseqsend_SOURCES` default vs parent include).
  - Check top-level `configure.ac`/subdir `Makefile.am` for conditional feature gates.

## `sources/multimedia/alsa-utils/seq/aseqsend/aseqsend.1`

- **Purpose**: User-facing CLI documentation for sending MIDI/SysEx (and UMP packet) data to ALSA sequencer ports.
- **Important symbols/configuration**:
  - Core modes: hex string input vs raw binary file input.
  - Key options: `-p` (destination), `-s` (file), `-i` (SysEx interval), `-u` (MIDI/UMP mode), `-l`, `-v`.
  - UMP note: input interpreted as raw UMP packets in 4-byte big-endian words when `-u` is `1` or `2`.
- **Dependencies**: Assumes ALSA sequencer ecosystem and compatible output ports.
- **Integration role**: Operational contract for `aseqsend.c`; defines expected behavior and arguments.
- **Risks**:
  - Man page has small formatting/text defects (e.g., `--list\FP`, “seqencer”, “4 each byte”) that can confuse users.
  - Documentation says interval in milliseconds; code converts to microseconds, so interpretation depends on correct conversion path.
- **Study notes**:
  - Cross-check option semantics against code for edge cases (empty input, invalid hex, malformed UMP data).
  - Validate UMP wording against actual packet parsing behavior in `send_ump`.

## `sources/multimedia/alsa-utils/seq/aseqsend/aseqsend.c`

- **Purpose**: Implements `aseqsend`, a CLI sender for ALSA sequencer output, supporting legacy MIDI byte stream and UMP packet modes.
- **Important symbols/configuration**:
  - Global state: `seq`, `port_name`, `send_data`, `send_data_length`, `ump_version`, `sysex_interval` (default `1000` us), `edev`.
  - CLI parsing via `getopt_long`:
    - `-p` target port, `-s` file, `-i` SysEx interval (ms -> us), `-u` MIDI version, `-l` list ports.
  - Data preparation:
    - `add_send_hex_data` + `parse_data` convert whitespace-separated hex to bytes.
    - `load_file` reads raw bytes and rejects SMF by checking `"MThd"` header.
  - ALSA setup:
    - `init_seq` opens sequencer, sets client name/version.
    - `create_port` makes writable app port.
    - `init_midi_event_encoder` allocates byte-stream encoder.
  - Send paths:
    - `send_midi_bytes`: encodes standard MIDI events, special handling for SysEx (`0xF0`..`0xF7`) with inter-message sleep.
    - `send_ump`: reads 4-byte words, derives packet length by UMP message type, outputs `snd_seq_ump_event_t`.
- **Dependencies**:
  - ALSA libs/headers: `asoundlib.h`, `ump_msg.h`, sequencer + MIDI event APIs.
  - Project headers: `aconfig.h`, `version.h`.
  - POSIX IO and process APIs (`open`, `lseek`, `read`, `usleep`, etc.).
- **Integration role**:
  - Concrete executable behind `aseqsend` command documented in man page.
  - Fits ALSA-utils `seq` toolset alongside monitor/playback tools (e.g., `aseqdump`, `aplaymidi`).
- **Risks**:
  - `send_ump` reads `data[0..3]` before checking remaining length in-loop body; protected by upfront `%4` alignment check in `main`, but fragile if reused.
  - `atoi` for `-i`/`-u` has no validation (negative/non-numeric input can produce unintended behavior).
  - `load_file` compares `read(...) != length` without robust partial-read loop handling.
  - On nonfatal file read errors, program exits success when `send_data` is null (may hide failure in scripts).
  - Memory and handles are minimally cleaned up (acceptable for short-lived CLI, but worth noting).
- **Study notes**:
  - Verify ALSA API expectations for `snd_seq_set_client_midi_version` values `0/1/2`.
  - Review whether `sysex_interval` default (`1000` us) intentionally matches documented 1 ms.
  - Add tests for malformed hex, unterminated SysEx, invalid port names, and UMP packet length/type combinations.

