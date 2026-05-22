# Research: sources/base-system/attr/libattr/attr_copy_action.c

## Purpose
Parses `/etc/xattr.conf` (`SYSCONFDIR/xattr.conf`) into in-memory match rules and returns per-attribute copy policy decisions.

## Important symbols/config
- `ATTR_CONF`: absolute config path macro.
- `struct attr_action { next, pattern, action }`: singly linked rule list.
- `static struct attr_action *attr_actions`: process-global cache.
- `attr_parse_attr_conf(ctx)`:
  - lazy-loads/parses config once,
  - supports actions `skip` and `permissions`.
- `attr_copy_action(name, ctx)`:
  - iterates rules with `fnmatch`,
  - returns first matching `action`, else `0`.
- Error path uses `error_context` (`quote`, `error`, `quote_free`).

## Dependencies
- libc parsing helpers (`strspn`, `strcspn`, `strndup`, `fnmatch`).
- Project constants `ATTR_ACTION_SKIP`, `ATTR_ACTION_PERMISSIONS` from `attr/libattr.h`.
- `error_context` reporting framework.

## Integration role
Provides policy abstraction for copy routines (`attr_copy_file`, `attr_copy_fd`) via callback chain:
- default check callback (`attr_copy_check_permissions`) delegates to this parser/policy engine,
- enables system administrator-driven inclusion/exclusion behavior without code changes.

## Risks
- Global mutable cache is not synchronized; concurrent first-use across threads could race.
- Parser is strict; malformed lines fail parsing and clear all cached actions, effectively disabling policy-based filtering.
- First-match ordering is reverse of file order (rules prepended while parsing), which may surprise maintainers.

## Study notes
- The code grows read buffer exponentially and retries; robust against larger config files.
- Comments (`#`) and blank lines supported; inline garbage after action triggers `EINVAL` parse failure.
