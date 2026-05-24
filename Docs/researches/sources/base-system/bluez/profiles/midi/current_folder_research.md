# Folder Research: sources/base-system/bluez/profiles/midi

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/midi/libmidi.c`

- Status: `OK`
- Implements BLE-MIDI packet translation logic between ALSA sequencer events and raw BLE MIDI I/O characteristic payload bytes. This is the core codec used by the profile driver.
- - `midi_write_init(struct midi_write_parser *parser, size_t buffer_size)`: initializes outbound parser state, allocates output stream and ALSA MIDI event decoder.

### `sources/base-system/bluez/profiles/midi/libmidi.h`

- Status: `OK`
- Defines the BLE-MIDI parser public interface shared by the BlueZ MIDI profile driver and parser implementation.
- - UUID constants:

### `sources/base-system/bluez/profiles/midi/midi.c`

- Status: `OK`
- Implements BlueZ MIDI GATT profile plugin runtime: device lifecycle, GATT discovery/notification setup, ALSA sequencer client/port setup, and bidirectional data flow between BLE-MIDI and ALSA.
- - `struct midi`: per-device runtime state, including device refs, GATT DB/client refs, notify callback id, ALSA client/port handles, and both parser instances.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
