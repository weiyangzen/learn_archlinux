# Research: sources/base-system/bluez/doc/bluetoothctl-le.rst

- Purpose: LE bearer management submenu documentation.
- Important symbols/config: `list`, `show`, `connect`, `disconnect`; explicitly documents scan report requirement before LE connect.
- Dependencies: `org.bluez.Device(5)` and active LE discovery context.
- Integration role: Bearer-specific control path for LE links, distinct from BR/EDR operations.
- Risks: Connection attempts without fresh advertising reports can timeout (`le-connection-abort-by-local` path described).
- Study notes: Use with scan submenu filters to ensure target devices are seen before connect attempts.
