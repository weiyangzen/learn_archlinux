# Group Research: group-000834-e8466f4b6ed4

## Scope summary
This group covers BlueZ protocol parser components centered on HCI/L2CAP and multiple upper-layer Bluetooth profiles (ATT, AVCTP/AVDTP/AVRCP, BNEP, HIDP, HCRP, CMTP/CAPI, CSR/Ericsson vendor paths).

## Cross-file integration highlights
- `hci.c` is the top-level dispatcher for command/event/ACL/SCO/vendor packets.
- `l2cap.c` is the ACL upper-layer multiplexer and reassembly/state manager.
- Profile-specific decoders are mostly stateless leaf modules selected by CID/PSM or vendor/manufacturer IDs.
- Vendor decoding chain includes `csr.c`, `ericsson.c`, and `bpa.c` hooks from `hci.c`.

## Primary risks across the group
- Heavy pointer arithmetic and packed-struct casting across files increases malformed-frame sensitivity.
- Multiple modules maintain static/global state (`manufacturer`, continuation/reassembly tables) that may cross-impact concurrent streams.
- Fixed-size tables in reassembly/state tracking can drop context under high channel concurrency.

## Per-file docs written
- `Docs/researches/sources/base-system/bluez/tools/parser/att.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/avctp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/avdtp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/avrcp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/bnep.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/bpa.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/capi.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/cmtp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/csr.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/ericsson.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/hci.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/hcrp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/hidp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/l2cap.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/parser/l2cap.h_research.md`
