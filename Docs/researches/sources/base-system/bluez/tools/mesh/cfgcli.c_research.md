# Research: sources/base-system/bluez/tools/mesh/cfgcli.c

## Purpose
Implements BlueZ mesh Configuration Client model command processor and CLI submenu. It builds/sends config opcodes, tracks pending responses/timeouts, parses incoming status messages, and persists resulting state to the mesh DB.

## Important Symbols
- Core command metadata:
- `struct cfg_cmd { opcode, rsp, desc }`
- static `cmds[]` mapping many config model opcodes.
- Request tracking:
- `struct pending_req`, `requests` queue, `wait_rsp_timeout`, `add_request`, `get_req_by_rsp`.
- Transport hooks:
- `send_msg` + `send_data` for config PDUs.
- `send_key_msg` + `key_data` for key material messages.
- `mgr_del_remote` callback for manager-side remote deletion.
- Response parsing:
- `msg_recvd(...)` handles composition, key status/list, bind/sub/pub, heartbeat, proxy/relay/friend/TTL, reset flows.
- CLI command handlers:
- `cmd_*` functions for all config operations.
- `cfg_menu` (`bt_shell_menu`) declares user-facing commands.
- Public API:
- `cfgcli_init(...)`, `cfgcli_get_comp(...)`, `cfgcli_cleanup()`.

## Dependencies
- Mesh protocol/constants and crypto helpers:
- `mesh/mesh-defs.h`, `mesh/prv-beacon.h`, `mesh/util.h`, `mesh/crypto.h`.
- Local modules:
- `util.h` (opcode encode/decode/status string/model names)
- `keys.h` (key phase/binding checks)
- `remote.h` (remote node bookkeeping)
- `mesh-db.h` (persistent JSON updates)
- `model.h`, `config-model.h`, `cfgcli.h`
- Shell runtime: `src/shared/shell.h`.

## Integration Role
This is the operational center of mesh configuration tooling:
- Upstream: shell commands and automation invoke `cmd_*` handlers.
- Midstream: builds/sends protocol messages and enforces one-inflight response per node/opcode.
- Downstream: on successful statuses, updates in-memory remote/key state and persists through `mesh-db.c`.

## Risks
- Large monolithic parser (`msg_recvd`) is hard to audit for corner cases.
- Some logical pitfalls:
- `cmd_hb_pub_set` checks `parms[1]` before calling `read_input_parameters`, using stale value.
- `each_addr` in remote iteration context includes `<= num_ele` in sibling file; consumers may see one extra address.
- State and queue lifecycles are global/static; multiple sessions would collide.
- Error handling is partly best-effort (many branches only warn when persistence fails).

## Study Notes
- Good reference for exact on-wire payload assembly for configuration model opcodes.
- `cfg_menu` documents complete operator command vocabulary and argument order.
- Supports virtual address/group flows by combining queue-managed labels with DB persistence.
