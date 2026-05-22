# Research: sources/base-system/btrfs-progs/Documentation/btrfs.rst
- Purpose: Top-level command manual describing global syntax, command families, and shared options for `btrfs`.
- Important symbols/config: Command group taxonomy (`filesystem`, `subvolume`, `device`, `balance`, `scrub`, `send`, `receive`, `inspect-internal`, etc.) and global verbosity/help controls.
- Dependencies: btrfs-progs suite and corresponding kernel support.
- Integration role: Navigation hub that links high-level administration tasks to specific subcommand manuals.
- Risks: Treating this page as exhaustive behavior spec without consulting subcommand pages can miss critical caveats.
- Study notes: Use as entry index; deep operational decisions should always defer to dedicated subcommand docs.

