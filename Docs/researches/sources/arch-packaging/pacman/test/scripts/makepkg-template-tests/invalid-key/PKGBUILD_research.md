# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/invalid-key/PKGBUILD

## Purpose
This file is a deliberately malformed `PKGBUILD` fixture used by pacman's `makepkg-template` test suite to validate parser rejection of invalid key/value syntax.

## Important Symbols / Config
- Single line content:
  - `# template input; []³|>=bar;`
- The line includes characters and structure that cannot be parsed as a valid key/value assignment expected by `makepkg-template` input handling.

## Dependencies
- Consumed by the local test harness under `sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/`.
- Expected behavior is defined externally in sibling `testcase-config`.

## Integration Role
- Acts as test input for the `invalid-key` scenario.
- Paired with expected exit code and stderr assertions in `testcase-config` to verify robust error signaling.

## Risks
- Very small fixture; risk is mostly semantic drift:
  - If parser diagnostics change wording or file path formatting, the paired test expectations can fail.
  - If fixture content is "fixed" accidentally, the negative test no longer exercises invalid-key handling.

## Study Notes
- The file is intentionally not a real `PKGBUILD`.
- Its value is in preserving exact invalid syntax characteristics used by regression tests.
