# Research: sources/base-system/btrfs-progs/Documentation/ch-volume-management-intro.rst

## Purpose
Intro chapter for Btrfs multi-device volume management concepts, terminology, and practical migration scenarios.

## Important symbols/config
- Core terms: `Type` (data/metadata/system), `Profile` (allocation/redundancy policy), `RAID level` mapping.
- Operational commands: `btrfs device add|remove`, `btrfs replace`, `btrfs balance ... convert=`.
- Worked scenario demonstrates profile conversion on unequal-size devices and resulting usable-space effects.

## Dependencies
- Relies on `mkfs.btrfs` profile definitions and `btrfs-balance` conversion behavior.
- Assumes mounted filesystem for most device-management operations.

## Integration role
- Bridge between conceptual RAID/profile model and concrete admin workflows.
- Provides safety guidance for failing-device cases (`device replace` over reduction-by-balance).

## Risks
- Converting to lower redundancy to remove a failing disk can worsen data risk.
- Balance conversions require workspace and can fail near-full conditions.
- Unequal device sizes can confuse expected usable capacity under mirrored profiles.

## Study notes
- Separate “capacity growth” from “redundancy change” in runbooks.
- Always model profile constraints before attempting device remove.
- Document fallback path to `btrfs device replace` for degraded hardware events.
