# Research: sources/base-system/bluez/doc/ciptool.rst

## Purpose
Manual for `ciptool`, a legacy utility for Bluetooth Common ISDN Access Profile (CIP) management and testing.

## Important symbols/config
- Key commands: `show`, `search`, `connect`, `release`, `loopback`.
- Device selection via `-i <hciX|BDADDR>`.
- Optional explicit PSM in connect/loopback, else SDP lookup.

## Dependencies
- Kernel CIP/CAPI support path.
- SDP availability for dynamic PSM discovery.
- Operational Bluetooth adapter (`hciX`).

## Integration role
Historical userspace operational tool documentation; relevant for legacy ISDN-over-Bluetooth environments and protocol transport testing.

## Risks
- CIP is niche/legacy; modern deployments may not exercise or maintain this path heavily.
- Sparse option surface implies limited diagnostics compared to newer tooling.

## Study notes
- `loopback` intentionally bypasses CAPI controller exposure, useful for transport-only validation.
- Document date (2003) signals potential historical relevance more than active feature evolution.
