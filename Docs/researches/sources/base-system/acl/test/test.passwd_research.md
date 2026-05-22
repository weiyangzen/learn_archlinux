# Research: sources/base-system/acl/test/test.passwd

## Purpose
Fixture passwd database for deterministic `getpw*` lookup behavior during tests via preloaded shim.

## Important Symbols / Config
- Includes users: `root`, `bin`, `daemon`, plus escaped-backslash names `domain\user` and `domain\12345`.
- Standard `/etc/passwd`-like fields: `name:x:uid:gid:gecos:home:shell`.

## Dependencies
- Parsed by `test_passwd.c` override functions.

## Integration Role
Enables stable username<->uid mapping and supports regression cases involving backslash escaping in ACL identities.

## Risks
- Minimal fixture may not capture NSS edge behaviors beyond covered regression names.

## Study Notes
- Backslash-containing names directly support cases asserted in `misc.test`.
