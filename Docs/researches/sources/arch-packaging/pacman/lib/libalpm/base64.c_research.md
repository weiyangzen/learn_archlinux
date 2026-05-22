# Research: sources/arch-packaging/pacman/lib/libalpm/base64.c

## Purpose
Embedded base64 decoder (adapted from PolarSSL) used for signature decoding workflows.

## Important Symbols / Config
- Static `base64_dec_map[128]` lookup table.
- `base64_decode`: validates input characters/padding and decodes to caller buffer.
- Encoder code is compiled out (`#if 0`), decoder-only footprint.

## Dependencies
- `base64.h`, `stdint.h`; no other libalpm internals directly.

## Integration Role
- Supports libalpm signature paths requiring conversion from base64-encoded signature blobs.

## Risks
- Legacy forked code from PolarSSL 0.14.2; future security/perf fixes from upstream are not automatic.
- Strict ASCII mapping and padding rules can reject edge-case malformed inputs (expected, but caller must handle errors).

## Study Notes
- Includes explicit Pacman adaptation notes in source comments, useful for provenance audits.
