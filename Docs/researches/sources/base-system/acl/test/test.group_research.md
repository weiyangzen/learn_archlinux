# Research: sources/base-system/acl/test/test.group

## Purpose
Fixture group database used by preload override library to provide deterministic `getgr*` lookup behavior in tests.

## Important Symbols / Config
- Entries include `root`, `bin`, `daemon`, `users`, and a very long group name (`looooooooo...group`).
- Format follows `/etc/group` style `name:passwd:gid:members`.

## Dependencies
- Parsed by `test_group.c` lookup shim.

## Integration Role
Stabilizes group name/GID resolution for ACL textual output and parsing scenarios.

## Risks
- Limited fixture breadth; tests may not cover all complex real-world group encodings.

## Study Notes
- Long-name entry likely exercises buffer/length handling in lookup code paths.
