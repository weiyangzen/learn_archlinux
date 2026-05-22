# Group Research: group-000787-a5f1eb7f5a64

## Group Scope
This group covers BlueZ Bluetooth library protocol headers and core SDP/UUID implementation files under `sources/base-system/bluez/lib/bluetooth`.

## Summary
- Focus area is low-level Bluetooth protocol ABI definitions (HCI, L2CAP, RFCOMM, SCO, HIDP, ISO, MGMT) and SDP/UUID logic.
- `mgmt.h` is the largest ABI map (controller ops/events/status and evolving feature flags).
- `sdp.c` is a large implementation hub for record modeling, binary PDU processing, synchronous and asynchronous discovery/attribute flows, and session management.
- `sdp.h`/`sdp_lib.h` define data model and public API contracts consumed by higher layers.
- `uuid.c`/`uuid.h` provide cross-module UUID normalization and symbolic constants.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/hci_lib.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/hidp.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/iso.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/l2cap.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/mgmt.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/rfcomm.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/sco.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/sdp.c_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/sdp.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/sdp_lib.h_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/uuid.c_research.md`
- `Docs/researches/sources/base-system/bluez/lib/bluetooth/uuid.h_research.md`
