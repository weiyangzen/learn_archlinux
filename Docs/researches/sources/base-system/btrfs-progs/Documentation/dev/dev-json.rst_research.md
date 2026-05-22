# Research: sources/base-system/btrfs-progs/Documentation/dev/dev-json.rst

## Purpose
Defines JSON output conventions for `btrfs-progs`: supported formatter types, command coverage, and schema/rowspec design recommendations.

## Important symbols/config
- Type catalog includes `number`, `str`-escaped strings, `bool`, `qgroupid`, `size`, `size-or-none`, `uuid`, `date-time`, `duration`.
- Serializer mechanism references `fmt_print()` and `struct rowspec` arrays.
- Enumerates commands with JSON support (`device stats`, `filesystem df`, `qgroup show`, several `subvolume` commands).
- Recommends stable key naming, minimal transformation for numeric values, and context-appropriate schema structure.

## Dependencies
- Depends on formatter implementations in userspace command code and rowspec definitions.
- Coupled with CLI plain-text output design where shared rowspec can be reused.

## Integration role
Provides consistency rules for machine-consumable outputs and helps prevent schema drift across commands.

## Risks
- “Any printf format” escape hatch can undermine type safety/consistency if overused.
- Command support list can lag implementation.

## Study notes
- Prefer typed formatters over ad-hoc printf strings to keep downstream parsing stable.
