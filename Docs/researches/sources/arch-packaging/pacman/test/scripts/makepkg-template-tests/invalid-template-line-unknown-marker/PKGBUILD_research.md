# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/invalid-template-line-unknown-marker/PKGBUILD

## Purpose
Minimal `PKGBUILD` fixture used by pacman `makepkg` template parser tests to trigger an error path for an unknown template marker.

## Important Symbols / Config
- `pkgname=foo`, `pkgver=1`: minimal package metadata to keep the fixture structurally valid.
- `build()` function:
  - Contains `# template boom; name=test` (line 5) intentionally using unknown marker `boom`.
  - Contains closing marker `# template end;`.
  - Includes placeholder build commands `perl Makefile.pl` and `make` that are not expected to execute in this negative test path.

## Dependencies
- Consumed by the `makepkg` test harness, paired with sibling `testcase-config`.
- Depends on template-marker parsing logic in `makepkg` internals and line-number aware diagnostics.

## Integration Role
Acts as the concrete input file for test case `invalid-template-line-unknown-marker`, validating that parser-level template validation rejects unknown markers before normal build execution.

## Risks
- Line number sensitivity: modifying comments/blank lines can break expected diagnostics (`.../PKGBUILD:5`).
- If marker syntax in `makepkg` evolves, this fixture may become stale or fail for the wrong reason.

## Study Notes
- The test is intentionally minimal and malformed only at one point, isolating parser behavior.
- Presence of `# template end;` confirms failure target is unknown marker token, not unmatched block termination.
