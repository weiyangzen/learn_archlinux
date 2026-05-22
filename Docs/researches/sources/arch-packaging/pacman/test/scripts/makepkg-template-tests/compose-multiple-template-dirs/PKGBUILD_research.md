# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/compose-multiple-template-dirs/PKGBUILD

## Purpose
This `PKGBUILD` is a minimal fixture used by pacman's `makepkg` template-composition tests. It provides only core metadata and intentionally omits `build()`/`package()` so those functions can be injected from external templates.

## Important symbols/config
- `pkgname=foo`: Static package identifier used as expected output baseline.
- `pkgver=1`: Static version marker used with template version matching.
- Template markers in comments:
  - `# template input; name=build; version=1;`
  - `# template input; name=package; version=1;`
  These instruct the harness/tooling to resolve and insert matching template bodies.

## Dependencies
- Depends on `makepkg` template-processing behavior in the pacman test harness.
- Depends on template files discoverable under testcase-provided template dirs (build and package templates).
- Consumed by shell test runner logic defined in sibling `testcase-config`.

## Integration role
- Acts as the input source text for the compose-multiple-template-dirs scenario.
- Cooperates with per-test CLI args (`--template-dir`) so template fragments can be composed in a deterministic order.
- Enables assertion that final rendered PKGBUILD contains generated `build()` and `package()` functions.

## Risks
- Fragile coupling to comment marker grammar; small format changes can break template recognition.
- If template version/name tags diverge from available template files, test may fail with missing insertion.
- Minimal metadata may hide regressions unrelated to template insertion (scope is intentionally narrow).

## Study notes
- The file is intentionally tiny (fixture style) and should stay minimal to isolate template-resolution behavior.
- Placement in `compose-multiple-template-dirs` indicates this case validates composition across more than one template directory, not standalone template parsing.
