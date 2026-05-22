# Research: sources/base-system/bluez/src/shared/btsnoop.h

## Purpose
Declares BTSnoop public interface, on-disk/monitor opcode constants, bus/type enums, and helper structs used when handling snoop packet metadata.

## Important Symbols and Config
- Format IDs: `BTSNOOP_FORMAT_*` (`HCI`, `UART`, `MONITOR`, `SIMULATOR`, etc.).
- Opcodes for monitor stream framing: `BTSNOOP_OPCODE_*`.
- Packet size guard: `BTSNOOP_MAX_PACKET_SIZE`.
- Header metadata structs: `btsnoop_opcode_new_index`, `btsnoop_opcode_index_info`, `btsnoop_opcode_user_logging`.
- API surface for lifecycle and I/O: `btsnoop_open/create/ref/unref/get_format/write*/read*`.

## Dependencies
- Standard integer/time types (`stdint.h`, `stdbool.h`, `sys/time.h`).
- Implemented by `btsnoop.c`.

## Integration Role
Contract boundary between capture producers/consumers and the BTSnoop backend implementation; used by code that needs neutral HCI trace persistence.

## Risks
- Constants encode protocol assumptions; mismatches with external producers break decode semantics.
- Exposed max packet size may silently constrain large vendor frames.

## Study Notes
- Header includes monitor-specific opcodes beyond classic snoop, signaling BlueZ monitor compatibility.
- PKLG support flag (`BTSNOOP_FLAG_PKLG_SUPPORT`) is opt-in at open time.
