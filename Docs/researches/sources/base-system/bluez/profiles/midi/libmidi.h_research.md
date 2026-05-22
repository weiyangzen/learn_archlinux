# Research: sources/base-system/bluez/profiles/midi/libmidi.h

## Purpose
Defines the BLE-MIDI parser public interface shared by the BlueZ MIDI profile driver and parser implementation.

## Important symbols and config
- UUID constants:
- `MIDI_UUID`: BLE MIDI service UUID (`03B80E5A-EDE8-4B33-A751-6CE34EC4C700`).
- `MIDI_IO_UUID`: BLE MIDI I/O characteristic UUID (`7772E5DB-3868-4112-A1A9-F2669D106BF3`).
- Protocol/size constants:
- `MIDI_MAX_TIMESTAMP` (`8191`), `MIDI_MSG_MAX_SIZE` (`12`), `MIDI_SYSEX_MAX_SIZE` (`4 * 1024`).
- Data structures:
- `struct midi_buffer` generic byte buffer view.
- `struct midi_write_parser` state for ALSA event -> BLE packet generation.
- `struct midi_read_parser` state for BLE raw bytes -> ALSA event decoding.
- Lifecycle APIs:
- `midi_write_init`, `midi_write_free`, `midi_write_reset`.
- `midi_read_init`, `midi_read_free`, `midi_read_reset`.
- Conversion APIs:
- `midi_read_ev(...)` for outbound BLE packet creation from sequencer events.
- `midi_read_raw(...)` for inbound BLE message parsing into sequencer events.
- Callback typedef:
- `midi_read_ev_cb` invoked when encoded packet chunks are ready.

## Dependencies
- Standard integer and bool headers.
- ALSA types: `snd_seq_event_t`, `snd_seq_event_type_t`, `snd_midi_event_t`.
- `malloc/free` ownership expectations from caller side via inline `*_free` helpers.

## Integration role
- Serves as the contract between `midi.c` (profile runtime) and `libmidi.c` (codec implementation).
- Also centralizes BLE UUID constants used both for GATT discovery and profile registration.

## Risks and constraints
- Inline free/reset helpers assume successful prior initialization and valid pointers.
- Fixed SysEx cap (`4 KiB`) may be insufficient for some long SysEx workflows.
- API naming is slightly counterintuitive (`midi_read_ev` produces outbound bytes), which can slow onboarding.

## Study notes
- Read this header first to map parser state machines before diving into `libmidi.c` logic.
- Distinguish parser directions:
- `write_parser` == writes to BLE stream.
- `read_parser` == reads from BLE stream.
