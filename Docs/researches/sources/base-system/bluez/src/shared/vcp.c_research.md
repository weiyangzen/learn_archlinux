# vcp.c Research

## Purpose
Implements Bluetooth Volume Control Profile stack support in shared BlueZ code, covering server-side VCS/VOCS/AICS GATT database, control-point handling, client-side discovery/read/notify wiring, and session management.

## Important Symbols and Config
- Core objects:
  - `struct bt_vcp` session state (local/remote db refs, gatt client/att, callbacks, pending ops, notify/pending queues).
  - `struct bt_vcp_db` with profile sub-objects `bt_vcs`, `bt_vocs`, `bt_aics`.
- Server control handlers:
  - VCS op handlers (`vcs_rel_vol_*`, `vcs_set_absolute_vol`, `vcs_mute/unmute`) with change-counter enforcement.
  - VOCS handler `vocs_set_vol_offset()` with range checks `[-255, 255]`.
  - AICS handlers for gain/mute/mode transitions with spec-specific ATT application errors.
- DB builders: `vocs_new()`, `aics_new()`, `vcs_new()` and `vcp_db_new()`.
- Client pipeline:
  - Service/characteristic discovery (`foreach_vcs/vocs/aics_service`, `foreach_*_char`).
  - Value reads and notify subscriptions (`vcp_read_value`, `vcp_register_notify`).
  - Async set-volume operation state machine (`pending_op`, timeout, resend coalescing).
- Session APIs: `bt_vcp_new`, `bt_vcp_attach`, `bt_vcp_detach`, `bt_vcp_register/unregister`, `bt_vcp_set_volume/get_volume`.

## Dependencies
- BlueZ shared stack: ATT/GATT client/server/db, queue, timeout, util.
- Bluetooth UUID constants and profile UUID/characteristic definitions from included headers.

## Integration Role
Provides reusable VCP implementation for both local-role and remote-role interactions, including callback integration for higher-level components.

## Risks and Edge Cases
- Code relies on global queues (`vcp_db`, `sessions`, `vcp_cbs`), so lifecycle bugs can affect all sessions.
- Several allocation paths (e.g., AICS descriptor string) and structure ownership are manual; leaks are possible if teardown paths diverge.
- Client set-volume path depends on receiving both write response and notify; timeout fallback handles stalls but may skip intermediate target volumes due to coalescing.
- Some handler definitions appear size-sensitive (e.g., VOCS handler table uses `sizeof(uint8_t)` while processing struct payload), worth targeted verification.

## Study Notes
- Implements both server and client behavior in one module; when studying changes, separate by path (`vcp->client` present vs absent).
- Change-counter logic is central to profile correctness and interoperability.
