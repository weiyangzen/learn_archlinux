# Research: sources/arch-packaging/devtools/src/lib/valid-version.sh

## Purpose
Defines accepted output formats for version-checking commands.

## Important symbols/config
- `DEVTOOLS_VALID_VERSION_OUTPUT_FORMAT=(pretty json)`.

## Dependencies
- Expected consumer: version subcommands that expose formatting flags.

## Integration role
Shared enum for consistent version command output validation.

## Risks
- Unsupported format requests rely on caller-side checks; this file has no logic.

## Study notes
Smaller matrix than search output formats (no plain mode declared).
