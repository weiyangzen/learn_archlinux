# Research: sources/arch-packaging/archinstall/tests/data/mirrorlists/test_with_country

## Purpose
Fixture mirrorlist representing a single-country grouped input, used to verify correct parsing when one country header precedes multiple server lines.

## Important Symbols / Config
- Reflector-generated metadata comment block.
- Single country heading:
  - `## United States`
- Mirror entries under that heading:
  - `Server = https://geo.mirror.pkgbuild.com/$repo/os/$arch`
  - `Server = https://america.mirror.pkgbuild.com/$repo/os/$arch`
- URL placeholders: `$repo`, `$arch`.

## Dependencies
- Consumed by mirrorlist-related tests in `sources/arch-packaging/archinstall/tests`.
- Depends on parser understanding of comment headings as country metadata rather than server directives.

## Integration Role
Serves as the canonical country-present baseline: simpler than multi-country fixture, richer than no-country fixture. It helps isolate whether parser logic correctly binds server lines to a single detected country context.

## Risks
- Country parsing can be sensitive to heading prefix (`## `); parser regressions could silently treat heading as generic comment.
- If tests only check server count, they may miss incorrect country association.
- Placeholder variables (`$repo`, `$arch`) are unexpanded by design; code that expects concrete paths may mis-handle fixture data.

## Study Notes
- Structurally between the other two fixtures: includes one country block and two servers.
- Useful control case for triaging failures in multi-country vs no-country handling.
