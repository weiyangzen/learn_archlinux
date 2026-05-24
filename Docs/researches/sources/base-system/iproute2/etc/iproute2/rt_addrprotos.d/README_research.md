# Research: sources/base-system/iproute2/etc/iproute2/rt_addrprotos.d/README

Source group: `group-003316-65f58c998f8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/etc/iproute2/rt_addrprotos.d/README`

### Purpose
This README defines how `rt_addrprotos.d` is used by `iproute2`: it is a drop-in config directory, and only files ending in `.conf` are parsed.

### Important Symbols / Configuration
- Directory: `rt_addrprotos.d/`
- File pattern: `*.conf`
- Behavior: `iproute2` scans the directory and processes matching files.

### Dependencies
- Consumer: `iproute2` command-line tools (the parser/loader logic in iproute2 runtime).
- Implicit dependency on filesystem ordering/contents of this directory.

### Integration Role
This is a contract file for operators/package maintainers: add protocol-related address config through separate `.conf` files instead of editing one monolithic file. It enables modular extension by packages or local admin overrides.

### Risks / Gotchas
- Non-`.conf` files are ignored silently.
- Misnamed files (wrong extension) can look “present” but have no effect.
- No details here about conflict resolution or precedence across multiple `.conf` files; ordering behavior must be verified in iproute2 source/docs before relying on overrides.

### Study Notes
- Treat this as a discovery hint, not full spec.
- Next step for deeper research: inspect parser implementation in iproute2 to confirm load order, duplicate-key handling, and failure behavior for malformed `.conf` entries.

