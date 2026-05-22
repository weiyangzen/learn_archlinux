# Research: `pkgbase_metadata.html`

## Purpose
Lists all package names belonging to a package base (`pkgbase`) with links to individual package detail pages.

## Important Symbols / Config
- Inputs: `packages_count`, iterable `packages` with `result.Name`.
- Title attribute uses translatable text for accessibility hint.

## Dependencies
- Route dependency: `/packages/<name>`.
- Translation filter `tr`.

## Integration Role
Provides quick navigation from pkgbase view to split-package entries.

## Risks
- Header label `Packages` is not passed through translation filter (unlike most strings), potentially inconsistent localization.

## Study Notes
- Minimal partial; good candidate to keep stable and reuse across pkgbase layouts.
