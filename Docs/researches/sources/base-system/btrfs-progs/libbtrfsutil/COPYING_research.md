# Research: sources/base-system/btrfs-progs/libbtrfsutil/COPYING

## Purpose
Canonical LGPL-2.1 license text used by `libbtrfsutil` distribution.

## Important symbols/config
- Declares GNU Lesser General Public License version 2.1 (February 1999).
- Contains redistribution, modification, static/dynamic linking, and relinking obligations.
- Includes no-warranty and liability disclaimer sections.

## Dependencies
- Legal dependency for all distributed source and binary artifacts in this library directory.

## Integration role
- Governs downstream reuse of `libbtrfsutil` (especially embedding/linking into other software).
- Aligns with README guidance that library API remains ioctl-based to keep LGPL boundary clear from GPL filesystem internals.

## Risks
- If omitted in packaging, downstream consumers may miss required terms.
- Potential compliance pitfalls for static linking/object relinking obligations in section 6 scenarios.

## Study notes
- This file is plain license provenance, not executable logic.
- Keep synchronized with source headers that reference LGPL terms.
