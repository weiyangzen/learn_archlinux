# Research: sources/base-system/attr/test/sort-getfattr-output

## Purpose
Normalizes `getfattr` multi-block output ordering so tests are stable when filesystem traversal or command output order differs.

## Important Symbols / Config
- Perl script logic:
  - `undef $/;` reads all stdin at once.
  - `split(/\n\n/, <>)` treats blank-line-separated blocks as sortable units.
  - `join("\n\n", sort ...)` outputs sorted blocks with double-newline separation.

## Dependencies
- Perl runtime.
- Upstream producers that emit blank-line-separated records (e.g., `getfattr` listings for multiple files).

## Integration Role
Used in `attr.test` pipelines (`... | sort-getfattr-output`) to remove non-semantic ordering noise before exact text comparisons.

## Risks
- Assumes block separator format stays as two newlines; format changes would break normalization.
- Full-input buffering is simple but not streaming-friendly for very large outputs.

## Study Notes
Minimal helper, but critical for deterministic assertions in multi-path and recursive attribute listing tests.
