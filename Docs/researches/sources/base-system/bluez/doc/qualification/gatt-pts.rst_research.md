# Research: sources/base-system/bluez/doc/qualification/gatt-pts.rst

## Purpose
This file is the BlueZ GATT qualification execution ledger for Bluetooth PTS. It records concrete, reproducible manual/interactive procedures and PASS outcomes for client/server GATT test cases.

## Important symbols/config
- Document metadata: `:PTS version: 8.5.3 Build 4`.
- Setup requirements:
  - Remove PTS device from known Bluetooth devices.
  - Set `KeySize=16` under `[GATT]` in `/etc/bluetooth/main.conf`.
- Primary command surfaces used in steps:
  - `bluetoothctl` (`scan`, `connect`, `pair`, `advertise`, `gatt.register-*`, `gatt.select-attribute`, `gatt.read`, `gatt.write`).
  - `btgatt-client` (discovery/read/write/notify flows, security retry toggles).
  - `btgatt-server` (server-side notify/attribute behavior).
- Test table schema: `Test name`, `Result`, `Kernel`, `BlueZ`, and free-form operator notes.

## Dependencies
- BlueZ user tools (`bluetoothctl`, `btgatt-client`, `btgatt-server`).
- Linux kernel Bluetooth stack.
- Bluetooth PTS automation/manual harness and PTS device.
- Runtime D-Bus object paths/handles and attribute registration prompts.

## Integration role
- Acts as evidence and playbook for GATT profile qualification in this repository’s BlueZ source tree.
- Couples environment setup + manual operator actions to specific PTS cases.
- Anchors regressions to known minimum passing baselines (kernel/BlueZ versions without backports).

## Coverage snapshot
- Total listed GATT test rows: 116 (all marked `PASS`).
- Category spread by test ID prefix:
  - `GAC` 2, `GAD` 11, `GAR` 52, `GAW` 37, `GAN` 3, `GAI` 4, `GAS` 2, `GAT` 3, `UNS` 2.
- Oldest passing versions repeatedly referenced: Linux `6.1`, BlueZ mainly `5.69`, with some cases at `5.72`/`5.73`.

## Risks
- High manual interaction burden (handle entry, prompt timing, authorization answers) increases nondeterminism.
- Hard-coded example handles/paths can drift across runs and environments.
- Qualification status is tied to specific historical kernel/BlueZ versions; may not imply current head behavior.
- Security-sensitive cases depend on precise pairing/encryption/auth state and `KeySize` override.

## Study notes
- This file is best treated as both compliance evidence and an operator runbook.
- Client-side sections (`CL/*`) and server-side sections (`SR/*`) are both present and heavily procedural.
- Reusable pattern: initialize transport/advertising, bind GATT objects, answer PTS prompts, then validate expected errors/notifications/reads/writes.
