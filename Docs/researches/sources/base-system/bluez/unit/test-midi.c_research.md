# Research: sources/base-system/bluez/unit/test-midi.c

## Purpose
Validates bidirectional conversion between BLE MIDI packet streams and ALSA sequencer events, including SysEx chunking/splitting behavior.

## Important Symbols / Config
- Core structs: `ble_midi_packet`, `midi_read_test`, `midi_write_test`.
- Fixture macros: `BLE_MIDI_PACKET_INIT`, `BLE_READ_TEST_INIT`, `BLE_WRITE_TEST_INIT`, event constructors (`NOTE_EVENT`, `CONTROL_EVENT`, `SYSEX_EVENT`).
- Key tests: `test_midi_reader` (raw BLE -> ALSA events), `test_midi_writer` (ALSA events -> BLE and reparse loopback).
- Event comparison helpers: `compare_events`, `compare_events_cb`.
- Test datasets: `midi1`, `midi2`, `midi3`, `midi4`, `midi5` covering notes/controllers/pitchbend and SysEx (including large fragmented SysEx).
- `NUM_WRITE_TESTS 100` loop stress for writer/parser roundtrip.

## Dependencies
- `profiles/midi/libmidi.h` parser/writer APIs.
- Shared tester framework (`tester_add` suite).
- GLib; ALSA event structures through libmidi interfaces.

## Integration Role
- Regression safety net for BLE MIDI profile packetizer/parser behavior.
- Ensures event semantic fidelity across encoding and decoding, including channel/control values and SysEx payload bytes.

## Risks
- Mostly deterministic fixture-based coverage; malformed packet fuzzing is limited.
- Roundtrip assumptions may miss cases where encoder+decoder share the same bug.
- Test names are human-readable but not namespaced paths (unlike many other BlueZ unit tests).

## Study Notes
- Good reference for BLE MIDI timestamped packet decomposition logic and SysEx segmentation expectations.
- `midi5` demonstrates handling ALSA’s common 256-byte SysEx split behavior.
