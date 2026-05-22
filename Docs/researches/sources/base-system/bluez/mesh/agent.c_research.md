# Research: sources/base-system/bluez/mesh/agent.c

## Purpose
Implements provisioning-agent request orchestration over D-Bus, including capability discovery and interactive OOB/public/private key prompts.

## Important symbols/config
- Core structs: `mesh_agent`, `agent_request`, `prov_action`, `oob_info`.
- Capability tables: `cap_table` maps strings to input/output masks and sizes; `oob_table` maps OOB metadata.
- Request flow: `create_request` -> method call -> reply handler (`simple_reply`, `numeric_reply`, `key_reply`).
- Methods sent to app agent: `GetAll(Properties)`, `DisplayNumeric`, `DisplayString`, `PromptNumeric`, `PromptStatic`, `PrivateKey`, `PublicKey`, `Cancel`.

## Dependencies
- `dbus_get_bus`, `l_dbus_*` APIs, `mesh_crypto_s1` for URI hash.
- Error codes from `mesh/error.h`.

## Integration role
Bridges provisioning protocol demands to application UI/UX and key entry while enforcing one outstanding request per agent.

## Risks
- Busy gating is per-agent single slot (`agent->req`), so overlapping workflows can fail if caller ordering is wrong.
- Strict fixed-length checks (16/32/64) in key replies; malformed app responses fail provisioning.

## Study notes
Review ownership cleanup (`agent_free`) and queue membership checks (`l_queue_find`) to understand cancellation and disconnect safety.
