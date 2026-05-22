# Research: sources/arch-packaging/pacman/test/scripts/makepkg-template-tests/last-template-dir-has-precedece/PKGBUILD.expanded

## Purpose
Defines the expected post-expansion PKGBUILD output for the testcase. Used as oracle content for asserting template selection precedence.

## Important symbols/config
- Preserves base lines:
  - `pkgname=foo`
  - `pkgver=1`
- Expanded template block:
  - `# template start; name=perl-module; version=1.0;`
  - `this should be included`
  - `# template end;`

## Dependencies
- Semantically tied to input `PKGBUILD` and `testcase-config` expected result.
- Must match the template resolved from the *last* template directory argument.

## Integration role
Serves as the canonical expected expansion state for this precedence test. Any mismatch indicates makepkg template resolution regression.

## Risks
- Line-ending or whitespace drift can cause false negatives in strict text comparisons.
- Duplicates expected data also present in `testcase-config`; divergence between files can confuse debugging.

## Study notes
The included line `this should be included` is the critical assertion payload showing that the final template directory wins.
