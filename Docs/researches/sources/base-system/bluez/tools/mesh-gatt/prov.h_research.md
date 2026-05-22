# Research: sources/base-system/bluez/tools/mesh-gatt/prov.h

## Purpose
Provisioning protocol public interface for session open, PDU ingestion, completion, and security-level control.

## Important Symbols / Config
- `provision_done_cb` callback signature.
- APIs: `prov_open`, `prov_data_ready`, `prov_complete`, `prov_set_sec_level`, `prov_get_sec_level`.

## Dependencies
- Requires `mesh_node` and provisioning input characteristic proxy.

## Integration Role
State machine entry point used by GATT RX/TX path during device provisioning.

## Risks
- Security level is mutable global state; callers can lower assurance if misconfigured.

## Study Notes
Review with `prov.c` expected PDU sizing/state transitions for correctness.
