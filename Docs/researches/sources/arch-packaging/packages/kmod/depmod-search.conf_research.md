# Research: sources/arch-packaging/packages/kmod/depmod-search.conf

## Purpose
Depmod configuration fragment defining module directory search order.

## Important symbols/config
- Directive: `search updates extramodules built-in`
- Installed by `PKGBUILD` to `/usr/lib/depmod.d/search.conf`

## Dependencies
Consumed by depmod/kmod tooling when generating module dependency maps.

## Integration role
Ensures module lookup precedence favors updated and external module trees before built-in modules.

## Risks
- Incorrect order can change module resolution behavior and lead to unexpected module selection.
- Conflict with other depmod.d fragments may produce non-obvious effective precedence.

## Study notes
Small but high-impact policy file; packaging explicitly installs it to shape system-wide module dependency generation.
