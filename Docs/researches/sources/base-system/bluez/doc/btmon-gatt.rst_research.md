# Research: sources/base-system/bluez/doc/btmon-gatt.rst

- Purpose: Teaches reconstruction of remote GATT databases from ATT traces in btmon output.
- Important symbols/config: Six-phase discovery model (primary/secondary/include/characteristic/descriptor/read), request/response examples, property bitmask interpretation, bidirectional client/server trace interpretation, table-building method.
- Dependencies: ATT protocol operations (`Read By Group Type`, `Read By Type`, `Find Information`, `Read`, `Find By Type Value`) and correctly ordered trace data.
- Integration role: Methodological reference for converting raw snoop logs into structured service/characteristic/descriptor inventories.
- Risks: Confusing local-vs-remote directionality (`<`/`>`) yields wrong reconstructed database.
- Study notes: Anchor reconstruction on handle ranges first, then map value handles/descriptors; stop conditions rely on `Attribute Not Found` responses.
