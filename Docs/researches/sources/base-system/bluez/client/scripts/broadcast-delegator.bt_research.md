# Research: sources/base-system/bluez/client/scripts/broadcast-delegator.bt

## Purpose
Configures a broadcast sink endpoint and starts advertising so a Broadcast Assistant can connect.

## Important symbols/config
- `endpoint.register 00001851-0000-1000-8000-00805f9b34fb 0x06`
- Follow-up interactive answers: `y`, `a`, `3`, `4` (endpoint capability/profile selections).
- `advertise on` to expose delegator for assistant discovery.

## Dependencies
- BlueZ endpoint registration support and LE Audio stack.
- Correct interpretation of interactive prompt sequence values.

## Integration role
Bootstraps the Scan Delegator side in delegated broadcast workflows; provides capabilities that assistant/source workflows consume.

## Risks
- Prompt-answer coupling is fragile: if BlueZ prompt order changes, script can misconfigure endpoint.
- No post-registration validation (`endpoint.list`/state checks absent).

## Study notes
UUID/preset interaction aligns this file with assistant/delegator workflow scripts in the same directory.
