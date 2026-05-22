# Research: sources/base-system/bluez/mesh/mesh.h

## Purpose
Public daemon-level mesh interface and DBus interface name constants.

## Important Symbols
- DBus names: `MESH_NETWORK_INTERFACE`, `MESH_NODE_INTERFACE`, `MESH_ELEMENT_INTERFACE`, etc.
- Initialization/lifecycle APIs: `mesh_init()`, `mesh_cleanup()`, `mesh_dbus_init()`.
- Transport/provision helper APIs: `mesh_send_pkt`, `mesh_send_cancel`, `mesh_reg_prov_rx`, `mesh_unreg_prov_rx`.
- Runtime getters: `mesh_beacon_enabled`, `mesh_relay_supported`, `mesh_friendship_supported`, `mesh_get_crpl`, `mesh_get_friend_queue_size`.

## Dependencies
- Forward declaration of `enum mesh_io_type`; used by startup path.

## Integration Role
- Primary include for modules interacting with daemon-global mesh services and DBus naming.

## Risks / Observations
- Centralizes many constants; interface drift here can impact multiple modules.

## Study Notes
- Explicit DBus interface constants make it easy to map code paths to public API surface.
