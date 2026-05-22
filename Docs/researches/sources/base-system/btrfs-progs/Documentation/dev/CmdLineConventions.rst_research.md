# Research: sources/base-system/btrfs-progs/Documentation/dev/CmdLineConventions.rst

## Purpose
Defines practical UI/CLI conventions for `btrfs-progs` commands: option naming, help text quality, output formatting, and verbosity behavior.

## Important symbols/config
- Core parser assumption: `getopt(3)`/`getopt_long` semantics.
- Canonical syntax: `btrfs [global options] subcommand [options] <parameters...>`.
- Explicit warning against optional option arguments (legacy pitfalls like `-czstd`).
- Verbosity scale documented as levels `0..4` and global quiet mode (`btrfs -q ...`).
- Output style norms: key/value shape, alignment, quote conventions, line-length guidance.

## Dependencies
- Depends conceptually on libc getopt behavior and existing command-help/manual pages.
- Cross-cuts all command implementations and review standards in `btrfs-progs`.

## Integration role
Acts as the CLI contract for human-facing behavior. It informs new command design, review checklists, and consistency between textual output and script-facing usage patterns.

## Risks
- The guidance is intentionally non-strict; uneven adoption can produce command UX drift.
- Existing legacy optional-arg interfaces are acknowledged as hard to fix without script breakage.

## Study notes
- Treat this as policy-level guidance, not API docs.
- When adding commands, verify short option collisions and semantic reuse across related subcommands.
