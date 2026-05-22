# Research: sources/base-system/attr/README

## Purpose
Short project orientation file: points users to canonical project site and documentation entry points.

## Important Symbols / Config
- Upstream home: `https://savannah.nongnu.org/projects/attr`.
- Build/install guidance reference: `doc/INSTALL`.
- Conceptual/runtime reference: `xattr(7)` man page.

## Dependencies
- Depends on packaged documentation tree containing `doc/INSTALL`.
- Assumes host environment has man pages for `xattr(7)` and related EA docs.

## Integration Role
Serves as minimal navigation layer for developers/packagers entering the source tree.

## Risks
- README itself contains no operational specifics; users may miss critical build dependencies unless they follow referenced docs.
- If downstream packaging omits `doc/INSTALL` or manual pages, this pointer becomes incomplete.

## Study Notes
- File is intentionally terse; operational behavior is defined in autotools files and man/documentation subtrees.
- Signals that extended attributes behavior should be studied primarily via manual pages, not README prose.
