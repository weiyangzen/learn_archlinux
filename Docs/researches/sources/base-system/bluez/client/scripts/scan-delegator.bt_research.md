# Research: sources/base-system/bluez/client/scripts/scan-delegator.bt

## Purpose
Scenario script/playbook for Scan Delegator operation: register endpoint, advertise for assistant connection, then receive/select/acquire delegated broadcast transports.

## Important symbols/config
- Executed commands: `power on`, endpoint registration (`00001851-...`), prompt answers (`y`, `a`, `3`, `4`), `advertise on`.
- Procedural comments describe:
- expected transport object creation by Broadcast Assistant stream assignment.
- `transport.select <path>` including encrypted flow with broadcast code prompt.
- optional code request (`no`) to ask assistant for code.
- target state transitions: `broadcasting` then `active` after `transport.acquire <path>`.

## Dependencies
- BlueZ Scan Delegator + Broadcast Assistant interoperability.
- Remote assistant device initiating and provisioning streams.
- Dynamic D-Bus object paths (`/org/bluez/hci0/dev_.../bis_n/fd_m`).

## Integration role
Documents and partially automates delegator-side receive pipeline in LE Audio broadcast assistant ecosystems.

## Risks
- Heavily interactive and timing-dependent; most critical steps are comments, not executable commands.
- Typo in comments (`brocast`, `Broadacast`) may confuse exact prompt matching for operators.

## Study notes
This file is a high-value operational guide for delegated broadcasts, emphasizing expected transport state progression.
