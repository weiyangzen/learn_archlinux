# Research: sources/base-system/bluez/src/adapter.h

## Purpose
Public API surface for BlueZ adapter lifecycle, discovery, pairing, authorization, and feature/capability checks. It is the central cross-module contract around `struct btd_adapter`.

## Important symbols/config
- Core adapter access/lifecycle: `adapter_init/cleanup/shutdown`, `btd_adapter_get_default`, `adapter_find*`.
- Device plumbing: `btd_adapter_get_device/find_device*`, `btd_adapter_device_found`, `btd_adapter_for_each_device`.
- Pairing/auth: `adapter_create_bonding`, `adapter_cancel_bonding`, passkey/pincode/confirm reply APIs, `btd_request_authorization*`.
- Driver extension contract: `struct btd_adapter_driver` with optional `experimental` flag.
- Feature flags: `enum experimental_features`, `enum kernel_features`; queried via `btd_adapter_has_exp_feature` and `btd_has_kernel_features`.
- Policy hooks: disconnect/connection-failure callbacks, PIN callback iterators, MSD callbacks, UUID allowlist APIs.

## Dependencies
- GLib/DBus types (`gpointer`, `DBusError`), Bluetooth address types (`bdaddr_t`), SDP (`sdp_list_t`), mgmt capabilities (`enum mgmt_io_capability`), and internal types (`btd_device`, `btd_gatt_database`, `queue`).

## Integration role
- Imported by most daemon subsystems (`device`, `agent`, `advertising`, `adv_monitor`, etc.) as the stable adapter contract.
- Bridges policy-level modules to kernel mgmt commands through async send/callback APIs like `btd_adapter_send_cmd_event_sync`.

## Risks
- Very broad API surface increases coupling; behavior changes can ripple across many modules.
- Several async callbacks and ownership-sensitive iterators imply lifetime hazards if caller discipline is weak.
- Feature-flag branching can produce hard-to-test combinatorial paths.

## Study notes
- Follow `adapter.c` implementation for ownership and call-order guarantees.
- Map callers of `btd_adapter_device_found` and bonding APIs to understand discovery/pairing state transitions.
