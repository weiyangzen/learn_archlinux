# Research: `sources/base-system/bluez/unit/test-mcp.c`

## Purpose
End-to-end scripted tests for Media Control Profile/Service (MCP/MCS/GMCS) in both client and server roles. Includes discovery/setup exchange scripts, characteristic behavior checks, control-point procedures, BlueZ-specific reread edge cases, and oversized-value update behavior.

## Important Symbols and Config
- Central config/harness:
  - `test_config` (role/callback/setup script/expected command/state)
  - `test_data` (db/server/client/mcp/mcs/io state)
  - `define_test(...)` macro for iovec-script-driven scenarios.
- Setup/discovery script macros:
  - `MCS_MTU_FEAT`, `MCS_PRIMARY_SERVICE`, `GMCS_FIND_CHRC`, `MCS_FIND_CHRC`, `GMCS_SETUP`, `MCS_SETUP`.
- Client-side callback families:
  - `cggit_*` characteristic checks
  - `mccp_*` media control point op dispatch/verification
  - reread edge tests (`cl_reread_*`, `cfg_cl_bluez_*`).
- Server-side callback families:
  - `sggit_*` characteristic read/write behaviors
  - state transition/control-point handling (`sr_mcp_*`)
  - oversized-notify/read-blob update tests (`sr_spn_*`).
- Grouped test registrars:
  - `testgroup_cl_cggit`, `testgroup_cl_mccp`, `testgroup_cl_extra`
  - `testgroup_sr_sggit`, `testgroup_sr_mcp`, `testgroup_sr_spn`.

## Dependencies
- BlueZ shared BLE layers: ATT, GATT DB/client/server, IO, queue.
- MCP/MCS APIs: `src/shared/mcp.h`, `src/shared/mcs.h`.
- BlueZ tester I/O scripting framework (iovec-driven ATT traffic playback).

## Integration Role
- High-value regression suite for MCP/MCS logic across both protocol directions.
- Validates practical interoperability details: CCC handling, notifications, command completion result mapping, long-value reread behavior under concurrent updates.
- Also tests BlueZ-specific behaviors beyond pure spec vectors.

## Risks
- Very macro-heavy and data-dense; understanding/fixing failures requires substantial context.
- Timing/order assumptions around notifications and rereads can be brittle under behavioral changes.
- Fixture handle constants and UUID mappings are tightly coupled to current service layout.

## Study Notes
- Read `test_setup`/`test_setup_server`, then `test_client`/`test_server` to understand flow.
- Follow one representative path per group (`CGGIT`, `MCCP`, `SR MCP`) before scanning full registration list.
- `cfg_*` objects are the most direct mapping from spec case to callback expectations.
