# Research: sources/base-system/glibc/support/bundled/linux/LICENSES/preferred/GPL-2.0

Source group: `group-002619-a71228caeab3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/support/bundled/linux/LICENSES/preferred/GPL-2.0`

**Purpose**  
Canonical SPDX license definition file for GPL v2 in the bundled Linux licensing tree. It provides both machine-readable metadata (`Valid-License-Identifier`, `SPDX-URL`, usage guide) and the full GPL-2.0 legal text.

**Important symbols / configuration**  
- `Valid-License-Identifier`: `GPL-2.0`, `GPL-2.0-only`, `GPL-2.0+`, `GPL-2.0-or-later`  
- `SPDX-URL`: points to SPDX canonical license page  
- `Usage-Guide`: maps legal intent to correct SPDX tag form (`-only` vs `-or-later`)  
- `License-Text`: complete GNU GPL v2 terms, including redistribution conditions, source-offer requirements, termination conditions, patent conflict clause, and warranty disclaimer.

**Dependencies**  
- Depends on SPDX tagging conventions and project licensing rules documentation referenced by the usage guide.  
- No code/runtime dependency; this is compliance/legal metadata content.

**Integration role**  
- Acts as a source-of-truth license artifact in the tree for tooling and humans.  
- Supports consistent SPDX header selection across source files.  
- Enables downstream redistribution/legal review by carrying the full operative license text.

**Risks**  
- Using `GPL-2.0+`/`-or-later` when `-only` is intended (or vice versa) changes legal grant scope.  
- Incorrect SPDX identifier in source headers can create compliance ambiguity.  
- GPL v2 copyleft/source-distribution obligations may conflict with proprietary distribution assumptions if misunderstood.

**Study notes**  
- Key operational clauses to revisit: Sections 2 and 3 (derivatives and source distribution), Section 4 (automatic termination), Section 7 (patent/other obligation conflicts).  
- Distinguish shorthand pairs: `GPL-2.0` ~= `GPL-2.0-only`, and `GPL-2.0+` ~= `GPL-2.0-or-later` in this file’s accepted identifiers.

