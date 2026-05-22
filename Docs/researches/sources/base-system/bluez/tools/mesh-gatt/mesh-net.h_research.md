# Research: sources/base-system/bluez/tools/mesh-gatt/mesh-net.h

## Purpose
Protocol constants and bitfield macros for Bluetooth Mesh proxy, network, transport, addressing, and status code handling.

## Important Symbols / Config
- Proxy types: `PROXY_NETWORK_PDU`, `PROXY_MESH_BEACON`, `PROXY_CONFIG_PDU`, `PROXY_PROVISIONING_PDU`.
- Address class macros: `IS_UNICAST`, `IS_VIRTUAL`, `IS_GROUP`, `IS_ALL_NODES`.
- Segmentation helpers: `SEG_MAX`, `MAX_UNSEG_LEN`, `MAX_SEG_LEN`.
- Key/index constants: `APP_IDX_DEV`, `NET_IDX_PRIMARY`, `APP_IDX_INVALID`.

## Dependencies
- Included broadly across `net.c`, provisioning, config model handlers, utilities, and node logic.

## Integration Role
Canonical shared contract for packet parsing/composition and behavioral checks.

## Risks
- Macro-heavy bit operations are easy to misuse and not type-safe.
- Some constants duplicate spec semantics; drift can silently break interoperability.

## Study Notes
When debugging payload issues, validate these macros first before higher-level logic.
