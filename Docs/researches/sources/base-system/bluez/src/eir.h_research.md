# Research: `sources/base-system/bluez/src/eir.h`

## Purpose
`eir.h` defines EIR/AD type constants, parsed data structures, and function prototypes for parsing/freeing/generating EIR and OOB payloads.

## Important Symbols and Config
- AD/EIR type constants (`EIR_FLAGS`, `EIR_NAME_COMPLETE`, `EIR_SVC_DATA16/32/128`, `EIR_TRANSPORT_DISCOVERY`, `EIR_MANUFACTURER_DATA`, etc.).
- Flag bit constants (`EIR_LIM_DISC`, `EIR_GEN_DISC`, `EIR_BREDR_UNSUP`, ...).
- Data container structs:
  - `struct eir_msd`, `struct eir_sd`, `struct eir_ad`, `struct eir_data`.
- APIs:
  - `eir_parse`, `eir_parse_oob`, `eir_create_oob`, `eir_data_free`, `eir_get_service_data`.

## Dependencies
- Includes SDP/UUID headers and shared queue declaration.
- Exposes queue-backed fields in `struct eir_data`, requiring callers to coordinate ownership with implementation rules.

## Integration Role
- Serves as interface bridge between low-level EIR parser/generator and higher-level device/property logic.
- Canonical location for AD type constants used in multiple places (including `device.c` checks like transport discovery data).

## Risks and Edge Cases
- `struct eir_data` is mutable and partially optional; uninitialized fields can cause leaks or stale state if reused incorrectly.
- Fixed-size payload arrays depend on strict length checking by implementation.
- Exposes internal representation details (queues/booleans) that create tighter coupling for consumers.

## Study Notes
- Treat `struct eir_data` as a transient parse object with explicit cleanup, not a long-lived shared state model.
- Keep AD constant usage aligned with Bluetooth spec revisions when adding new types.
