# libarchive-compat.h Research

## Purpose
Provides inline compatibility wrappers for selected libarchive APIs.

## Important Symbols And Config
- `_alpm_archive_read_free`
- `_alpm_archive_compressed_ftell`
- `_alpm_archive_read_open_file`
- `_alpm_archive_filter_code`
- `_alpm_archive_read_support_filter_all`
- Include guard: `LIBARCHIVE_COMPAT_H`

## Dependencies
- Consumed in units already including libarchive types/symbols.

## Integration Role
- Centralizes API abstraction and reduces version-specific conditionals in consumers.

## Risks
- Wrapper assumptions must track libarchive API evolution.

## Study Notes
- Header-only inline design keeps call overhead minimal.
