# Research: sources/base-system/bash/lib/intl/version.c

## Purpose
Defines exported `libintl` runtime version integer.

## Important Symbols and Configuration
- Global symbol: `int libintl_version = LIBINTL_VERSION;`
- Encoding convention comment: `(major << 16) + (minor << 8) + subminor`.
- Includes optional `config.h` and required `libgnuintl.h` for `LIBINTL_VERSION` macro.

## Dependencies
- Build-time configuration via `HAVE_CONFIG_H`.
- Version macro source: `libgnuintl.h`.

## Integration Role
- Provides a linkable runtime version value for compatibility checks and tooling that needs programmatic libintl version visibility.

## Risks and Edge Cases
- If build system and headers are out of sync, reported version can diverge from actual library packaging expectations.
- Simple global; low algorithmic risk.

## Study Notes
- Extremely small file, but important ABI-facing symbol in libintl builds.
