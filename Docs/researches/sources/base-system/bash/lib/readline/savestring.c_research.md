# Research: sources/base-system/bash/lib/readline/savestring.c

## Purpose
Provides function-form `savestring` for backward compatibility after macro/public-header changes.

## Important Symbols / Config
- `char *savestring(const char *s)`: allocates via `xmalloc`, copies via `strcpy`.

## Dependencies
- `config.h`, `<string.h>`, `xmalloc.h`.

## Integration Role
Maintains compatibility for callers expecting a linkable `savestring` symbol.

## Risks
- Straightforward allocation wrapper; primary risk is unchecked caller assumptions about lifetime.

## Study Notes
- Mirrors macro behavior from older interfaces.
