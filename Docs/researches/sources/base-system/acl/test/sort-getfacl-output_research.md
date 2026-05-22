# Research: sources/base-system/acl/test/sort-getfacl-output

## Purpose
Small Perl helper that normalizes `getfacl` recursive output ordering by sorting ACL record blocks separated by blank lines.

## Important Symbols / Config
- `undef $/;` reads entire stdin as one string.
- Splits on `\n\n`, sorts records lexicographically, rejoins with double newlines.

## Dependencies
- Perl interpreter.
- Input format assumption: blank-line-separated ACL entries.

## Integration Role
Used by recursion tests to reduce nondeterminism from filesystem traversal order.

## Risks
- Lexicographic record sorting can still be affected by locale unless environment is fixed (`LC_MESSAGES=C` is set, but collation may still differ if `LC_COLLATE` changes).

## Study Notes
- Minimal, intentionally format-preserving normalizer.
