# Research: sources/base-system/btrfs-progs/Documentation/btrfs-map-logical.rst
- Purpose: Documents `btrfs-map-logical`, mapping logical addresses to physical device extents.
- Important symbols/config: Inputs are logical bytenr ranges; output identifies backing device IDs/offsets and mirror-related mapping details.
- Dependencies: Requires access to valid filesystem metadata and chunk tree mappings.
- Integration role: Troubleshooting bridge between filesystem-level offsets and block-device-level evidence (I/O errors, forensic sectors, hardware logs).
- Risks: Address confusion (logical vs physical) can lead to incorrect remediation on the wrong device region.
- Study notes: Use with scrub/device stats and kernel logs to correlate corruption reports to specific media locations.

