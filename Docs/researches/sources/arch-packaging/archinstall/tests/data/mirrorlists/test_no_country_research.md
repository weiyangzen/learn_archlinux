# Research: sources/arch-packaging/archinstall/tests/data/mirrorlists/test_no_country

## Purpose
Fixture mirrorlist for testing parser behavior when no country header (`## <country>`) is present and only raw `Server` lines appear after metadata comments.

## Important Symbols / Config
- Reflector metadata comment block identical in shape to other fixtures.
- No country marker lines.
- Mirror entries:
  - `Server = https://geo.mirror.pkgbuild.com/$repo/os/$arch`
  - `Server = https://america.mirror.pkgbuild.com/$repo/os/$arch`
- URL placeholders: `$repo`, `$arch`.

## Dependencies
- Used by `archinstall` test suite fixture-loading paths under `tests/data/mirrorlists`.
- Exercises parser defaults/fallback logic for uncategorized server entries.

## Integration Role
Covers an edge/compatibility case where mirrorlists may be syntactically valid for pacman but omit country grouping comments, ensuring parser does not require country headings to produce usable mirror entries.

## Risks
- Parsers that implicitly require a prior country header could drop or misclassify these servers.
- Tests may miss behavior around assigning default country labels (e.g., `None`, `Unknown`) unless explicitly asserted in test code.
- Shared metadata comments across fixtures can hide meaningful differences if test assertions are too broad.

## Study Notes
- Core delta versus `test_with_country`: same two servers but without `## United States` heading.
- Good fixture for validating resilience to minimal mirrorlist structure.
