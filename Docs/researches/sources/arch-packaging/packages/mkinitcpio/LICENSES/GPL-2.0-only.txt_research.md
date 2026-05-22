# Research: sources/arch-packaging/packages/mkinitcpio/LICENSES/GPL-2.0-only.txt

## Purpose
This file contains the complete GNU General Public License version 2 text (`GPL-2.0-only`). In this repository segment, it serves as canonical licensing terms for components declared GPLv2-only.

## Important symbols/config
- No executable symbols or configuration directives.
- Core legal constructs represented:
- Scope and definitions for "Program" and derivative works.
- Redistribution/modification requirements (sections 1-3), including source availability obligations.
- Automatic termination on non-compliant distribution (section 4).
- "No warranty" and damages limitation clauses (sections 11-12).
- Version constraint is explicit: `2.0 only` (not "or later" by filename semantics).

## Dependencies
- Compliance dependency across packaging and distribution tooling: this license text must be available when GPLv2-only artifacts are shipped.
- No runtime/build dependency.

## Integration role
- Acts as a legal reference artifact under `LICENSES/` in `mkinitcpio` packaging sources.
- Enables traceable licensing for redistribution channels and package review processes.
- Complements SPDX-style identifiers by providing full human-readable terms.

## Risks
- Mislabeling (`GPL-2.0-only` vs `GPL-2.0-or-later`) can cause redistribution policy errors.
- Missing accompanying source or written-offer practices for binaries can create GPL non-compliance exposure.
- Editing canonical text can invalidate legal certainty; file integrity matters.

## Study notes
- Contains both enforceable terms and FSF guidance appendix ("How to Apply These Terms...").
- For packagers, the key operational checkpoint is ensuring binary distribution paths satisfy section 3 source-code obligations.
