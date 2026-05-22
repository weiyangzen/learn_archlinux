# Research: sources/base-system/bluez/mesh/model.c

## Purpose
Implements mesh access/model layer logic: model registry, appkey bindings, subscriptions (group/virtual), publication state, opcode encode/decode, and inbound/outbound access message handling.

## Important Symbols
- `struct mesh_model`: per-model runtime (callbacks, bindings, subs, virtual subs, publication config).
- `mesh_model_rx()`: decrypts access payload (app/dev/virtual key paths) and dispatches to internal/external model handlers.
- `msg_send()`: encrypts application payload and hands it to network layer (`mesh_net_app_send`).
- Binding APIs: `mesh_model_binding_add/del/get_bindings`, `mesh_model_app_key_delete`.
- Subscription APIs: `mesh_model_sub_add/del/ovrt/...` + virtual label variants.
- Publication APIs: `mesh_model_pub_set/get`, `mesh_model_publish`, `mesh_model_send`.
- Storage conversion: `mesh_model_add_from_storage`, `mesh_model_convert_to_storage`.
- Opcode helpers: `mesh_model_opcode_set/get`.

## Dependencies
- Crypto (`mesh_crypto_payload_encrypt/decrypt`), node/net/appkey/config/keyring subsystems.
- DBus emission for external model callbacks (`MessageReceived`, `DevKeyMessageReceived`, `UpdateModelConfiguration`).

## Integration Role
- Bridge between decrypted network/application traffic and model behavior/state.
- Owns key model policy decisions (binding checks, publish enable/sub enable constraints).

## Risks / Observations
- Complex callback branching for internal vs external models; behavior depends on callback presence.
- Virtual address lifecycle relies on reference counting (`mesh_virtual.ref_cnt`); leaks or premature free are high-impact if misused.
- In `mesh_model_update_opts()`, second comparison uses `mod->pub_enabled` when applying sub option; likely logic bug (should compare `sub_enabled`).

## Study Notes
- Internal models are restored via `restore_model_state()` after registration, reapplying bindings/publication callbacks.
- Access decryption tries dev key path first for AID 0, then app/virtual key resolution based on destination type.
