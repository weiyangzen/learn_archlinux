# Research: sources/base-system/bash/doc/fdl.txt

## Purpose
`fdl.txt` is a plain-text rendering of GNU Free Documentation License v1.3 for easy reading, shipping, and license compliance without requiring Texinfo tools.

## Important symbols/config
- Structured as numbered sections (`0` through `11`) plus addendum.
- Preserves legal definitions and constraints from GFDL, including:
- `Invariant Sections`, `Cover Texts`, `Transparent` vs `Opaque` copies.
- Modification requirements (`A`–`O`) and termination/reinstatement clauses.
- Relicensing window language for MMC/CC-BY-SA historical transition.

## Dependencies
- No build dependency for consumption (plain ASCII text).
- Content dependency: should remain synchronized with canonical source (`fdl.texi`).

## Integration role
- Distribution-friendly legal file likely installed or bundled with docs.
- Acts as grep/search-friendly counterpart to markup and binary formats.

## Risks
- Manual edits can diverge from Texinfo source and create legal/documentation mismatch.
- Historical dates and URLs are fixed by license text; attempts to “modernize” could invalidate canonical wording.

## Study notes
- Use this file for quick policy checks during packaging/review.
- For source-of-truth modifications, update `fdl.texi` first and regenerate to avoid parallel-maintenance errors.
