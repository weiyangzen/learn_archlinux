# error.c Research

## Purpose
Maps libalpm error codes to readable localized strings and provides handle error getter.

## Important Symbols And Config
- `alpm_errno(alpm_handle_t *handle)`.
- `alpm_strerror(alpm_errno_t err)` with category-rich switch (system/db/transaction/pkg/signature/deps/retrieve/capability errors).

## Dependencies
- `alpm.h` error enums and `handle.h` errno storage.

## Integration Role
- Canonical user-facing error text source for frontends and diagnostics.

## Risks
- New error enums require switch updates or they degrade to generic fallback.

## Study Notes
- Includes wrappers for external library failure classes (`libarchive`, `libcurl`, `gpgme`).
