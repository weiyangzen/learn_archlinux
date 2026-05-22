# Research: sources/base-system/bluez/tools/mesh-gatt/gatt.h

## Purpose
Defines GATT framing constants and API for packet segmentation/reassembly and DBus-based characteristic I/O.

## Important Symbols / Config
- `MAX_GATT_SIZE` sized for provisioning public key payloads.
- SAR constants: `GATT_SAR_COMPLETE/FIRST/CONTINUE/LAST`.
- API: `mesh_gatt_sar`, `mesh_gatt_write`, `mesh_gatt_notify`, `mesh_gatt_is_child`, `mesh_gatt_cleanup`.

## Dependencies
- Uses `GDBusProxy` and callback signatures from `gdbus/gdbus.h`.

## Integration Role
Boundary between BlueZ characteristic transport and mesh network/provisioning engines.

## Risks
- Header declares `mesh_gatt_cleanup`; current `gatt.c` does not implement it, indicating API drift.

## Study Notes
Track SAR header bit usage carefully; these bits gate all incoming and outgoing mesh proxy/provisioning traffic.
