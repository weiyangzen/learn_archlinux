# Research: sources/base-system/bluez/client/btpclient/gap.c

## Purpose
Implements the full BTP GAP service bridge over BlueZ D-Bus: adapter settings, discovery, advertising, connect/disconnect, pairing agent flows, and GAP events.

## Important symbols/config
- Constants/interfaces:
  - `AD_PATH`, `AG_PATH`, `AD_IFACE`, `AG_IFACE` define exported local D-Bus objects for advertisement and agent.
- Global state:
  - `static struct l_dbus *dbus`, `static struct btp *btp`, `static bool gap_service_registered`.
  - `static struct ad ad` tracks advertisement model fields and queues.
- Major command handlers:
  - Settings: `btp_gap_set_powered/connectable/discoverable/bondable`.
  - Discovery: `btp_gap_start_discovery`, `btp_gap_stop_discovery`.
  - Advertising: `btp_gap_start_advertising`, `btp_gap_stop_advertising`.
  - Link/security: `btp_gap_connect`, `btp_gap_disconnect`, `btp_gap_pair`, `btp_gap_unpair`, passkey response handlers.
  - Agent setup: `btp_gap_set_io_capabilities` with register/reregister logic.
- Event emission helpers:
  - `btp_gap_device_found_ev`, `btp_gap_device_connection_ev`, `btp_identity_resolved_ev`, `update_current_settings`.

## Dependencies
- Heavy ELL D-Bus builder/proxy usage.
- BlueZ shared AD/BTP data models (`src/shared/ad.h`, `src/shared/btp.h`).
- Shared cache/helpers from `btpclient.h`.
- Interacts with CORE registration flow.

## Integration role
This is the largest behavioral module and effectively the runtime Bluetooth control surface for BTP tests. It both executes commands and asynchronously translates BlueZ property changes into BTP events.

## Risks
- Multiple asynchronous method-call paths have optimistic assumptions and partial cleanup; failures can leave ad/agent interface state inconsistent.
- `dupuuid2str` 128-bit formatting appears suspicious (repeated `uuid[6]`, out-of-order bytes), likely malformed UUID text output.
- Some property/message paths use minimal validation and can dereference missing device pointers.
- Typo `clear_discovery_filter_reaply` hints low polish; not functional risk itself but indicates review debt.

## Study notes
Key architectural pattern: command handlers do minimal computation and delegate to BlueZ D-Bus methods; event side is driven by proxy property changes and synthesized BTP events.
