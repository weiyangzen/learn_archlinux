# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/template-without-version/templates/template-without_version.template

## Purpose
This file is an intentionally empty makepkg template fixture used by the pacman `makepkg-template-tests` suite to validate failure behavior when a template filename does not expose a detectable version segment.

## Important Symbols / Config
- File: `template-without_version.template`
- Size: `0 bytes`
- Type: regular empty text file
- Naming pattern under test: uses `template-without_version` (underscore before `version`) rather than a recognized version-bearing template name pattern.

## Dependencies
- Referenced by inline template markers inside neighboring test `PKGBUILD`:
  - `# template start; name=template-without_version`
- Evaluated by makepkg template test harness configuration in neighboring `testcase-config`.

## Integration Role
- Part of test case directory:
  - `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/template-without-version/`
- Works with:
  - `PKGBUILD` fixture invoking template expansion region.
  - `testcase-config` expecting exit code `255` and error output:
    - `Couldn't detect version for template './makepkg-template-tests/template-without-version/templates/template-without_version.template'`
- Confirms template-resolution error path rather than normal template content substitution.

## Risks
- Empty content means semantic behavior is driven by filename/path conventions; renaming this file can silently invalidate test intent.
- If makepkg template version detection logic changes, this fixture may become stale (false positives/negatives in expected failure mode).

## Study Notes
- This is a provenance-heavy fixture: behavior is defined by location + naming + harness expectations, not file body.
- Keep as `0 bytes` unless test goals change to cover parser/content errors instead of version detection.
