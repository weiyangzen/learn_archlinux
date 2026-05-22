# Group Research: group-000786-c1d5cd8b3844 (worker slot 47)

## Scope Summary
This group covers core BlueZ Bluetooth library sources under `sources/base-system/bluez/lib/bluetooth/`, focused on:
- Base Bluetooth type/util APIs (`bluetooth.h` / `bluetooth.c`)
- HCI protocol ABI + userspace request helpers (`hci.h` / `hci.c`)
- Protocol-specific management headers for BNEP and CMTP (`bnep.h`, `cmtp.h`)

The reviewed files are all readable text C/C headers (no binary/unreadable artifacts in this manifest).

## Cross-File Integration Notes
- `bluetooth.h` provides shared primitives (`bdaddr_t`, endian helpers, utility prototypes) used by all other files.
- `hci.h` defines the HCI ioctl/wire ABI; `hci.c` is the concrete transport and convenience wrapper implementation on top of that ABI.
- `bluetooth.c` contributes shared behavior (`bt_error`, address conversion, company ID lookup) that higher-level HCI and tooling logic depend on.
- `bnep.h` and `cmtp.h` are declarative protocol-management surfaces for kernel/userspace interaction via ioctls and packed structs.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/bluetooth.c_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/bluetooth.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/bnep.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/cmtp.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/hci.c_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/hci.h_research.md`
