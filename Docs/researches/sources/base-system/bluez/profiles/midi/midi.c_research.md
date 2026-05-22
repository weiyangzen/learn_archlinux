# Research: sources/base-system/bluez/profiles/midi/midi.c

## Purpose
Implements BlueZ MIDI GATT profile plugin runtime: device lifecycle, GATT discovery/notification setup, ALSA sequencer client/port setup, and bidirectional data flow between BLE-MIDI and ALSA.

## Important symbols and behavior
- `struct midi`: per-device runtime state, including device refs, GATT DB/client refs, notify callback id, ALSA client/port handles, and both parser instances.
- `midi_device_probe(...)` / `midi_device_remove(...)`: allocate and cleanup per-device state attached to `btd_service`.
- `midi_accept(...)`: main connection-accept path.
- Opens ALSA sequencer (`snd_seq_open`), nonblocking mode, client name, creates a simple port.
- Installs event filter for supported MIDI event types.
- Hooks ALSA poll fd into BlueZ `io` loop with `midi_write_cb`.
- Initializes parser pair (`midi_read_init`, `midi_write_init` using MTU-3 payload size).
- Discovers MIDI service/characteristic and starts initial read for notification flow.
- `midi_disconnect(...)`: tears down parsers, io, ALSA resources, notify registration, client/db refs.
- `midi_write_cb(...)`: reads pending ALSA events, encodes via `midi_read_ev`, writes BLE packets with write-without-response.
- `midi_io_value_cb(...)`: handles inbound BLE notifications; loops `midi_read_raw` parse and emits ALSA events with `snd_seq_event_output_direct` when complete.
- GATT helpers: `handle_characteristic`, `handle_midi_io`, `midi_io_initial_read_cb`, `midi_io_ccc_written_cb`, `foreach_midi_service`.
- Plugin registration:
- `midi_profile` with `.remote_uuid = MIDI_UUID`, LE bearer, high priority, auto-connect.
- `BLUETOOTH_PLUGIN_DEFINE(...)` binds init/exit.

## Dependencies
- BlueZ core/plugin APIs: profile, device, service, adapter, GATT client/db, IO loop, logging, ATT error conversion.
- ALSA sequencer APIs for client/port/event operations.
- `libmidi` parser APIs and UUID constants.
- GLib allocation helpers (`g_new0`, `g_free`).

## Integration role
- Entry point for BLE MIDI support inside BlueZ daemon.
- Connect path wires BLE notifications and outbound writes to ALSA sequencer endpoints visible to local MIDI applications.
- Uses `libmidi` as strict codec layer, keeping transport/resource orchestration in this file.

## Risks and edge cases
- Potential callback ordering race if GATT notifications arrive before parser/setup completion, though current flow initializes parsers before service discovery loop ends.
- Uses `strcat(device_name, " Bluetooth")` on fixed buffer sized for suffix; relies on prior bounded name copy logic and could still truncate long names.
- Error paths mostly clean resources, but complexity of multi-step setup means maintenance risk for leaks/regressions when modifying accept path.
- Inbound parse errors only log `"Wrong BLE-MIDI message"`; malformed devices may generate noisy logs.

## Study notes
- Follow data path in this order: `midi_accept` -> `midi_write_cb` (ALSA->BLE) and `midi_io_value_cb` (BLE->ALSA).
- Event filter list in `midi_accept` documents explicit MIDI event coverage expected by this profile.
- MTU-dependent outbound parser sizing (`mtu - 3`) is key BLE ATT payload detail.
