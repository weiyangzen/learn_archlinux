# Research: sources/base-system/bash/lib/intl/textdomain.c

## Purpose
Implements `textdomain(3)` behavior for selecting/querying current default message domain.

## Important Symbols / Config
- Function symbol mapped as `TEXTDOMAIN` (`__textdomain` in glibc, `libintl_textdomain` otherwise).
- Uses global state `_nl_current_default_domain`, `_nl_default_default_domain`, `_nl_msg_cat_cntr`.
- Writes are protected by `_nl_state_lock` via `gl_rwlock_*` macros.

## Dependencies
- `gettextP.h`, `libgnuintl.h`/`libintl.h`, and locking primitives (`lock.h` or glibc internal locks).

## Integration Role
Core domain-selection API affecting lookup of translation catalogs across gettext calls.

## Risks / Edge Cases
- Memory ownership transitions (old/new domain strings) must remain correct to avoid leaks/UAF.
- Counter increments are relied upon for cache invalidation; regressions can cause stale catalogs.

## Study Notes
- Simple API surface but central global-state mutation point in gettext runtime.
