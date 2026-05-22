# Research: sources/base-system/bluez/doc/bluetoothctl-admin.rst

- Purpose: Documents `bluetoothctl` admin submenu for service allow-list policy control.
- Important symbols/config: `allow [clear/uuid...]`; maps to `org.bluez.AdminPolicySet(5)` `ServiceAllowList`; references `AdminPolicyStatus`.
- Dependencies: Requires BlueZ admin policy D-Bus interfaces and policy-aware controller/device stack.
- Integration role: Administrative gate for restricting allowed service UUIDs, useful for managed/security-constrained deployments.
- Risks: Misconfigured allow-list can unintentionally block required profiles; UUID format confusion (16-bit vs full UUID) can create policy mistakes.
- Study notes: The file is intentionally narrow (single command family) and should be read alongside general `bluetoothctl` and org.bluez policy docs.
