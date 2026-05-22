# Research: sources/base-system/bash/lib/intl/localcharset.h

## Purpose
Public declaration and contract for locale encoding canonicalization (`locale_charset`).

## Important Symbols / Config
- `extern const char * locale_charset (void);`
- Extensive canonical encoding name list (GNU canonical charset namespace) in comments.

## Dependencies
- C/C++ linkage guards only (`extern "C"`).

## Integration Role
Defines the API consumed by libintl callers needing reliable canonical encoding names.

## Risks
- Canonical name reference list is documentation-only here; drift can occur versus implementation tables.
- Contract explicitly warns invalidation on `setlocale` or locale env changes, easy for callers to misuse.

## Study Notes
- Header doubles as policy documentation: preferred naming rules, MIME notes, and synonym caveat (`ASCII` vs `ANSI_X3.4-1968`).
