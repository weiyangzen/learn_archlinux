# Research: sources/base-system/btrfs-progs/Documentation/ch-seeding-device.rst

## Purpose
Explains seeding-device workflow: immutable seed filesystem plus writable sprout device(s), including lifecycle and caveats.

## Important symbols/config
- Seeding flag toggles: `btrfstune -S 1` and `btrfstune -f -S 0`.
- Required operations: mount seed RO, `btrfs device add` writable device, remount/mount RW from writable side.
- Seed UUID behavior: randomized per mount for seed-backed instances.
- Kernel note: since 6.17, direct seed mount and sprouted mount cannot coexist simultaneously.

## Dependencies
- Depends on multi-device management (`btrfs device add/delete`) and profile constraints (`single`/`dup` practical guidance).

## Integration role
- Supports image-based deployment patterns and reusable base datasets.
- Documents advanced/chained seeding as niche but possible topology.

## Risks
- Clearing seed flag invalidates dependent sprouted filesystems.
- Older remount path had snapshot-cleanup leakage (fixed 5.11+), still important for legacy kernels.
- Multi-device seed setups are more fragile; recommended scope is single-device seed.

## Study notes
- Treat seed lifecycle as immutable artifact management.
- Record explicit kernel-version constraints in operations docs.
- Prefer clean unmount/remount transitions over ad-hoc remount-only workflows.
