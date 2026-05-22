# Research: sources/base-system/btrfs-progs/Documentation/btrfs-replace.rst
- Purpose: Command reference for online/offline device replacement in a Btrfs filesystem.
- Important symbols/config: `start`, `status`, `cancel`; source/target device specification, foreground/background behavior, and read-error handling modes.
- Dependencies: Requires mounted writable filesystem, healthy metadata path for relocation bookkeeping, and adequate target device capacity.
- Integration role: Planned maintenance and incident response mechanism for failing media without full rebalance/rebuild workflows.
- Risks: Replacing the wrong device ID/path is a high-impact operator error; interruption handling must be understood before production use.
- Study notes: Pair with `btrfs device stats` and scrub results to justify replacement triggers and validate post-replace integrity.

