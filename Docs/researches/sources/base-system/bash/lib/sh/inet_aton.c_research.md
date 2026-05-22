# Research: sources/base-system/bash/lib/sh/inet_aton.c

## Purpose
Compatibility implementation of `inet_aton` for IPv4 textual parsing.

## Important symbols/config
- Enabled when lacking system `inet_aton` and network headers exist.
- `inet_aton(const char *cp, struct in_addr *addr)` supports legacy formats:
  - `a.b.c.d`, `a.b.c`, `a.b`, `a`
  - decimal/octal/hex components.
- Validates ranges per component form; emits network-byte-order result via `htonl`.

## Dependencies
- `<netinet/in.h>`, `<arpa/inet.h>`, ctype macros.

## Integration role
Used by network-open helpers (`netopen.c`) on portability targets.

## Risks
- Permissive legacy numeric forms can surprise modern strict parsers.
- IPv4-only.

## Study notes
Code is historical BSD/DEC lineage imported through GNU libc snapshots.
