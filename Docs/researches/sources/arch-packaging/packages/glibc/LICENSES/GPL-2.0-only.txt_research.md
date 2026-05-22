# Research: sources/arch-packaging/packages/glibc/LICENSES/GPL-2.0-only.txt

## Purpose
This file carries the full GNU General Public License v2 text for the `GPL-2.0-only` licensing designation. It documents copyleft obligations for material licensed strictly under GPL version 2.

## Important symbols/config
- License identity by filename: `GPL-2.0-only.txt`.
- Core legal sections present:
- Terms 0-10 covering copying, modification, distribution, source-offer obligations, and termination.
- "NO WARRANTY" clauses (sections 11-12).
- "How to Apply These Terms" appendix.
- Key compliance trigger: redistribution of binaries requires corresponding source or valid written offer (Section 3).

## Dependencies
- No runtime dependency.
- Strongly tied to packaging/legal automation that maps SPDX identifiers to files under `LICENSES/`.

## Integration role
- Enables glibc package source bundles to include canonical GPLv2 text for auditability and redistribution compliance.
- Supports maintainers and downstream packagers when validating obligations tied to GPLv2-only components.

## Risks
- Filename/text semantic mismatch risk: the text itself is GPLv2 base text; "only" constraint is expressed by filename/metadata context, not a modified body.
- If packaging metadata incorrectly pairs components with `-only` versus `-or-later`, downstream license interpretation may be wrong.

## Study notes
- Observed file stats: 17,337 bytes, 117 lines, ASCII text with long lines.
- Content is byte-identical to `GPL-2.0-or-later.txt` in this workspace; distinction is representational (identifier-level), not textual.
