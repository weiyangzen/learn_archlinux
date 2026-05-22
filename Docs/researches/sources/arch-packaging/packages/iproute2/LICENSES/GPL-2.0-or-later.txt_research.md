# Research: sources/arch-packaging/packages/iproute2/LICENSES/GPL-2.0-or-later.txt

## Purpose
Contains the full GNU General Public License version 2 text (with "or later" applicability as indicated by filename) for components in this package tree that are distributed under copyleft terms.

## Important symbols/config
- Filename-level SPDX-style indicator: `GPL-2.0-or-later`.
- Major operative sections present:
  - Redistribution/modification conditions (Sections 1-3).
  - License acceptance and downstream pass-through (Sections 5-6).
  - Patent/conflict handling (Section 7).
  - Warranty and liability disclaimer (Sections 11-12).
- FSF address and standard GPLv2 template appendix are included.

## Dependencies
- Legal/process dependency on source notices that declare GPL coverage and version option ("version 2 or any later version").
- Packaging/compliance tools depend on this canonical text for attribution bundles and license audits.

## Integration role
- Serves as authoritative copyleft license text for `iproute2` packaging artifacts where GPL terms apply.
- Complements other license files in `LICENSES/` to document multi-license distribution conditions.

## Risks
- Filename says `-or-later`, but actual applicability still depends on per-file/per-component copyright notices.
- Repackaging without corresponding-source offer mechanisms can violate Section 3 obligations.
- Internal consumers may over-apply GPL terms to non-GPL files if provenance mapping is not maintained.

## Study notes
- File size matches manifest (`17337 bytes`), consistent with near-complete GPLv2 body plus appendix.
- Practical compliance focus should include source availability path, notice retention, and downstream license-copy inclusion.
