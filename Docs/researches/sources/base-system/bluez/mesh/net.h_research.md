# Research: sources/base-system/bluez/mesh/net.h

## Purpose
Primary network-layer header: protocol bitfield macros, friend/message structs, heartbeat structs, and exported network APIs.

## Important Symbols
- Packet header macros: segmentation/key/opcode/relay/SZMIC masks and shifts (`SEG_HDR_SHIFT`, `KEY_HDR_SHIFT`, `SEQ_ZERO_HDR_SHIFT`, etc.).
- Limits: `MAX_UNSEG_LEN`, `MAX_SEG_LEN`, `FRND_CACHE_MAX`, `MSG_CACHE_SIZE`.
- Transport opcodes: `NET_OP_*` values for ACK/friend/proxy/heartbeat.
- Core structs: `mesh_friend`, `mesh_friend_msg`, heartbeat pub/sub structs.
- APIs covering lifecycle, key ops, attach/detach IO, app/ctl send paths, heartbeat config, destination registration, friend management.

## Dependencies
- Mesh IO and node forward declarations; many API users include this as the network contract.

## Integration Role
- Defines compile-time protocol grammar and runtime interfaces consumed by model/config/friend/provision modules.

## Risks / Observations
- Large macro surface means bitfield mistakes propagate broadly; strict test coverage is essential.
- Typo in function parameter name (`enabla`) is harmless but indicates low-level API polish issues.

## Study Notes
- Header provides enough detail to reconstruct on-wire packet header layout and SAR semantics without reading all implementation code.
