# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/systemd/resolved.conf.d/archiso.conf

## Purpose
This file is a `systemd-resolved` drop-in configuration shipped inside ArchISO baseline `airootfs`. It explicitly enables multicast DNS behavior in live/system image environments.

## Important Symbols / Config
- File type: `resolved.conf.d` drop-in fragment.
- Section: `[Resolve]`
- Key: `MulticastDNS=yes`
- Comment indicates intent: default `systemd-resolved` behavior for archiso.

## Dependencies
- Runtime service: `systemd-resolved` must be present and active for this setting to apply.
- Config loading model: systemd drop-in directories merge with base `resolved.conf`; precedence/order with other drop-ins can override this value.
- Network stack context: mDNS usefulness depends on local link multicast support and name resolution expectations in the live environment.

## Integration Role
- Lives under `airootfs/etc/systemd/resolved.conf.d/`, so it is embedded into the generated ISO root filesystem.
- Contributes to out-of-box host/service discovery on local networks during live sessions and installer workflows.
- Aligns ArchISO baseline behavior with environments where `.local` style multicast name discovery is expected.

## Risks / Caveats
- Enabling mDNS can increase multicast traffic on some networks.
- If another drop-in sets `MulticastDNS=no`, effective behavior depends on drop-in ordering.
- In restricted enterprise networks, multicast resolution may be blocked or undesirable, causing inconsistent discovery behavior.

## Study Notes
- File is very small (81 bytes) and intentionally narrow in scope.
- No additional resolver options are set here; DNSSEC, LLMNR, fallback DNS, etc. remain controlled elsewhere.
- Useful follow-up: inspect sibling ArchISO `systemd` drop-ins to understand total name-resolution policy in the final image.
