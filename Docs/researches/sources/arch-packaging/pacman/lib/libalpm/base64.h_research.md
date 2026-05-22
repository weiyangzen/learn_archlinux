# Research: sources/arch-packaging/pacman/lib/libalpm/base64.h

## Purpose
Decoder-focused base64 header exposing error codes and decode API used by signature routines.

## Important Symbols / Config
- `POLARSSL_ERR_BASE64_BUFFER_TOO_SMALL`
- `POLARSSL_ERR_BASE64_INVALID_CHARACTER`
- `base64_decode(unsigned char *dst, size_t *dlen, const unsigned char *src, size_t slen)`

## Dependencies
- Uses `size_t` from `<string.h>` include.
- Naming preserves PolarSSL-style constants for compatibility with imported decoder.

## Integration Role
- Thin API boundary for decode functionality consumed by higher-level signature helpers.

## Risks
- Error constant naming (`POLARSSL_*`) may be surprising in non-PolarSSL code paths.

## Study Notes
- Encode API remains documented but disabled, indicating intentional one-way usage in this repository.
