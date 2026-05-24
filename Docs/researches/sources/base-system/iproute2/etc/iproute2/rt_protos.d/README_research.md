# Research: sources/base-system/iproute2/etc/iproute2/rt_protos.d/README

Source group: `group-003317-841ad474bc22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/etc/iproute2/rt_protos.d/README`

### Purpose
Explains how `iproute2` loads routing protocol-name mappings from this directory.

### Important symbols / configuration
- File discovery rule: only files ending in `.conf` are processed.
- Scope: every `.conf` file in `rt_protos.d` is scanned by `iproute2` commands.

### Dependencies
- Depends on `iproute2` supporting directory-based config loading for `rt_protos`.
- Depends on correctly named config files (`*.conf`).

### Integration role
- Serves as operator/developer guidance for extending route protocol definitions without editing a single monolithic file.
- Implies a drop-in configuration model where multiple files can contribute entries.

### Risks
- Misnamed files (not ending in `.conf`) will be silently ignored.
- Ambiguity about processing order is not documented here; conflicting entries across multiple files could be hard to reason about.
- README does not define validation/error behavior for malformed `.conf` files.

### Study notes
- Follow-up source target: inspect parser/loader code in `iproute2` for file order, conflict resolution, and parse-failure behavior.
- Document actual expected syntax for each `.conf` file from adjacent examples or man pages.

