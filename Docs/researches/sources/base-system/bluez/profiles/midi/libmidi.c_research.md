# Research: sources/base-system/bluez/profiles/midi/libmidi.c

## Purpose
Implements BLE-MIDI packet translation logic between ALSA sequencer events and raw BLE MIDI I/O characteristic payload bytes. This is the core codec used by the profile driver.

## Important symbols and behavior
- `midi_write_init(struct midi_write_parser *parser, size_t buffer_size)`: initializes outbound parser state, allocates output stream and ALSA MIDI event decoder.
- `midi_read_init(struct midi_read_parser *parser)`: initializes inbound parser state, allocates SysEx accumulation buffer and ALSA MIDI event encoder.
- `midi_read_ev(...)`: converts one ALSA sequencer event into one or more BLE-MIDI packet fragments, invoking callback when a packet is full.
- `read_ev_sysex(...)`: special SysEx outbound framing; handles split packets and required dual timestampLow bytes (before `0xF0` and before `0xF7`).
- `read_ev_others(...)`: outbound non-SysEx handling with running-status awareness and packet rollover on `-ENOMEM` from ALSA decode.
- `midi_read_raw(...)`: inbound BLE byte parser; recovers timestamp, running status, SysEx continuation/completion, and emits ALSA event payload via ALSA encode helpers.
- `update_ev_timestamp(...)`: computes timestamp deltas and overflow compensation from BLE timestamps and local monotonic time. Contains `TODO` note that event timestamp assignment is not yet applied to `snd_seq_event_t`.
- Helper internals: `buffer_append_*`, `buffer_reverse_get/set`, `sysex_eox_len`, `handle_end_of_sysex`, `append_timestamp_high_maybe`, `append_timestamp_low`.

## Dependencies
- GLib: `g_get_monotonic_time`, `MIN`, `g_assert` (tests).
- BlueZ assert path in production: `btd_assert` via `src/backtrace.h` (gated by `MIDI_TEST`).
- ALSA sequencer MIDI conversion API: `snd_midi_event_new/free/reset_encode/reset_decode/encode/decode/encode_byte`, `snd_seq_ev_set_sysex`.
- Header contract from `libmidi.h` (`MIDI_MAX_TIMESTAMP`, parser structs, constants).

## Integration role
- Consumed by `profiles/midi/midi.c` as the parser layer bridging BLE GATT writes/notifications and ALSA sequencer I/O.
- Outbound direction: ALSA event -> `midi_read_ev` -> callback sends BLE packets.
- Inbound direction: BLE notification bytes -> `midi_read_raw` -> ALSA sequencer event output.

## Risks and edge cases
- `update_ev_timestamp` currently does not set ALSA event timestamp (`TODO`), so timing metadata is computed but not propagated.
- Incomplete SysEx segments intentionally mark `ev->type = SND_SEQ_EVENT_NONE`; callers must treat this as partial state, not hard failure.
- Parser assumes buffers sized to MTU-derived limits and `MIDI_SYSEX_MAX_SIZE`; oversized/abnormal streams can stress truncation behavior.
- Running-status logic is sensitive to malformed byte sequences; function returns consumed count even when `ev->type` is cleared.

## Study notes
- BLE-MIDI framing details are encoded directly in logic (timestampHigh first-byte semantics, timestampLow per message, SysEx special handling).
- Outbound parser state key fields: `rstatus`, `rtime`, `midi_stream.len`.
- Inbound parser state key fields: `rstatus`, `timestamp_high/low`, `timestamp`, `sysex_stream.len`.
- This file is the best entry point for understanding protocol translation correctness and potential timestamp behavior gaps.
