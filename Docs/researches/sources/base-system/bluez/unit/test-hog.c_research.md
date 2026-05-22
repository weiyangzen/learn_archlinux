# Research: `sources/base-system/bluez/unit/test-hog.c`

## Purpose
ATT/GATT scripted tests for HID over GATT (`hog-lib`) discovery/report paths. Exercises profile attach and expected request/response sequences for multiple HOG qualification scenarios.

## Important Symbols and Config
- Harness structs: `test_pdu`, `test_data`, `context`.
- Macros: `raw_pdu`, `define_test`, plus scripted `false_pdu` sentinel style.
- Core flow:
  - `create_context` builds socketpair, ATT channel (`g_attrib_new`), and `bt_hog` instance.
  - `test_handler` validates incoming client ATT requests against scripted PDUs.
  - `send_pdu` returns scripted ATT responses.
  - `test_hog` attaches HOG to ATT (`bt_hog_attach`).
- Main registers several `/TP/HG..` test cases with long per-case ATT traces.

## Dependencies
- BlueZ profile and ATT/GATT layers:
  - `profiles/input/hog-lib.h`
  - `attrib/gattrib.h`
  - shared ATT/GATT/queue/tester utilities.
- GLib channel/watch loop and Unix `SOCK_SEQPACKET` pair.

## Integration Role
- Ensures `bt_hog` emits correct ATT transactions for service/characteristic discovery and report map/report descriptor flows.
- Provides regression coverage against Bluetooth qualification-style interaction scripts.

## Risks
- Byte-level scripted PDUs are rigid; minor behavior changes require large fixture updates.
- Test readability is low due long hex sequences and limited symbolic annotation.
- Minimal explicit negative/error assertions beyond strict byte equality.

## Study Notes
- Read `create_context` + `test_handler` first: all test cases are data-driven through `pdu_list`.
- The value is in the scripted ATT sequences in `main`, not in complex code logic.
