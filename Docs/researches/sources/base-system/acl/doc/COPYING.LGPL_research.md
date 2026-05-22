# Research: sources/base-system/acl/doc/COPYING.LGPL

## Purpose
Primary license text for most `acl` package components under GNU LGPL v2.1, with note that some components are GPL-2 (see `COPYING`).

## Important Symbols / Config / Interfaces
- License identifier: GNU Lesser General Public License Version 2.1 (February 1999).
- Key linkage/distribution mechanics: Sections covering "work that uses the library", relinking rights, shared-library mechanism option, and source/object redistribution obligations.
- Warranty and liability disclaimers parallel GPL structure.

## Dependencies
- Depends on component-level license notices in source files to determine actual applicability.
- Operationally linked to build/distribution practices (shipping objects, shared libs, source access).

## Integration Role
Defines legal boundary that allows broader linking use (including non-free applications) while preserving user freedom to modify/relink the LGPL library.

## Risks / Watchpoints
- Static-link or bundled distribution without relinkable objects/source path may violate LGPL conditions.
- Incomplete notice propagation in downstream packages is a common compliance failure mode.
- Mixed GPL/LGPL code paths require careful segregation in packaging and notices.

## Study Notes
- For engineering decisions, focus on Section 6-style obligations around executables and relinking.
- Keep license handling automated in release pipelines to reduce compliance drift.
