# Research: sources/base-system/bluez/doc/bluetoothctl-gatt.rst

- Purpose: Full GATT submenu reference for browsing, selecting, reading/writing, notifying, and local GATT database construction.
- Important symbols/config: High-value commands: `list-attributes`, `select-attribute`, `read`, `write`, `notify`, fd flows (`acquire-*` / `release-*`), plus application/service/characteristic/descriptor register/unregister commands.
- Dependencies: `org.bluez.GattService(5)`, `GattCharacteristic(5)`, `GattDescriptor(5)`, `GattManager(5)`.
- Integration role: Central interactive tool for both remote GATT client operations and local server/application prototyping.
- Risks: Requires correct selection context before many operations; flag/handle misuse in local registration can create invalid attribute layouts.
- Study notes: Split mental model into two modes: remote interaction (read/write/notify) and local schema authoring (register-* workflow).
