# Research: sources/base-system/acl/doc/TODO

## Purpose
Tiny maintainer reminder file listing unresolved documentation tasks.

## Important Symbols / Config / Interfaces
- Action items:
  - `check documentation`
  - `add manual pages for POSIX functions`

## Dependencies
- Implicit dependency on existing doc/manpage corpus and POSIX ACL API coverage.

## Integration Role
Captures historical documentation debt; indicates known gaps between implementation and formal user/developer references.

## Risks / Watchpoints
- Stale TODO implies possible missing/undermaintained documentation for POSIX functions.
- Consumers relying only on man pages may miss API usage details.

## Study Notes
- Treat as signal to verify manpage completeness before relying on docs as normative API reference.
