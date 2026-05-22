# Research: sources/base-system/btrfs-progs/Documentation/btrfs-inspect-internal.rst
- Purpose: Low-level reference for `btrfs inspect-internal` subcommands that expose internal trees, superblocks, mappings, and object-ID resolution.
- Important symbols/config: Key actions include tree/super dumps, inode/logical resolution, min device size checks, root/subvolume ID resolution, and swapfile mapping helpers.
- Dependencies: Relies on detailed Btrfs on-disk format knowledge and often direct device access; output aligns with kernel structures and generation counters.
- Integration role: Primary forensic/engineering interface when high-level commands are insufficient for debugging corruption, mapping, or layout anomalies.
- Risks: Interface is intentionally low-level and can change; interpreting raw tree output incorrectly is a common operator hazard.
- Study notes: Use read-only diagnostic discipline first, then escalate to rescue actions only after correlating tree, super, and chunk evidence.

