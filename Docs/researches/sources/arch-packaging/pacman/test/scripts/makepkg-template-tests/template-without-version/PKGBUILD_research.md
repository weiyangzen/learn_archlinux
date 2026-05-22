# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/template-without-version/PKGBUILD

## Purpose
Minimal `PKGBUILD` fixture used by pacman's `makepkg` template test suite to validate failure behavior when a referenced template does not expose a detectable version marker.

## Important Symbols / Config
- `pkgname=foo`: placeholder package identity for isolated test execution.
- `pkgver=1`: baseline package version in the fixture itself; not used to satisfy template version detection.
- `build()`: contains template markers:
  - `# template start; name=template-without_version`
  - `# template end;`
- `make install`: simple command inside templated block, acting as synthetic payload for template processing.

## Dependencies
- Consumed by pacman test harness scripts under `test/scripts/makepkg-template-tests`.
- Depends on corresponding template file at `templates/template-without_version.template` (same test case directory), which intentionally lacks detectable version metadata.
- Behavior expectations are paired with `testcase-config` in the same folder.

## Integration Role
Acts as the input package script that triggers the `makepkg` template parser. Its specific `name=template-without_version` marker links this fixture to the negative-path scenario asserted in the test configuration.

## Risks
- The test is tightly coupled to exact template naming (`template-without_version`); renames can silently invalidate intent.
- If parser rules for version detection change, this fixture may stop representing the intended failure mode and require synchronized updates.

## Study Notes
- This file is intentionally sparse to isolate parser behavior rather than package build logic.
- Key learning target is the semantics of `# template start/end` comment directives in Arch packaging tests.
