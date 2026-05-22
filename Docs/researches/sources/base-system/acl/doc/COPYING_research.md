# Research: sources/base-system/acl/doc/COPYING

## Purpose
Repository license text for GNU GPL v2, plus package-level note that some `acl` components are GPL-2 while most are LGPL-2.1.

## Important Symbols / Config / Interfaces
- License identifier in content: GNU General Public License Version 2 (June 1991).
- Core obligations described: source availability for binaries, copyleft for derivative works, preservation of notices, no additional recipient restrictions.
- Warranty clauses: explicit "AS IS" no-warranty and liability limitation sections.

## Dependencies
- Directly paired with `doc/COPYING.LGPL` to describe mixed licensing in this package.
- Applies based on per-file source annotations elsewhere in project sources.

## Integration Role
Legal compliance artifact distributed with source/binary packages; informs downstream redistribution, modification, and combination constraints.

## Risks / Watchpoints
- Misclassifying file-level license (GPL vs LGPL) creates compliance risk.
- Shipping binaries without corresponding source offer/availability can violate terms.
- Integrating GPL-covered components into incompatible proprietary distributions is legally constrained.

## Study Notes
- Treat this document as mandatory compliance reference, not implementation guidance.
- For packaging audits, cross-check each source header against this package-level statement.
