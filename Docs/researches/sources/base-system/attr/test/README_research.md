# Research: sources/base-system/attr/test/README

## Purpose
Human-oriented guidance for running the `attr` test suites and historical context for ext2/xfs-related xattr tests.

## Important Symbols / Config
- Recommended commands:
  - `make test` at repository root for FS-independent tests.
  - `cd test; make ext` for ext-specific tests.
- Attribution/context:
  - Andreas Gruenbacher test set origins.
  - Notes from `nathans@sgi.com` about portability and ext2 boundary-condition specifics.

## Dependencies
- Assumes root project build/test machinery exists.
- Refers to additional `make ext` target not defined in this file.

## Integration Role
Serves as operator documentation explaining which subset is generic vs filesystem-specific.

## Risks
- README is brief and may drift from current build targets over time.
- Mentions ext2-specific assumptions that might confuse users running modern filesystems.

## Study Notes
This file clarifies why many tests are reused by XFS test workflows while some boundary tests remain filesystem-specific.
