# Research: sources/desktop/glib/LICENSES/LicenseRef-old-glib-tests.txt

Source group: `group-009733-94a63cafacc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/LICENSES/AFL-2.0.txt`
- **Purpose:** Full text of Academic Free License 2.0 for components that declare `AFL-2.0`.
- **Important symbols/configuration:** Explicit source-code availability clause (Sec. 3), attribution notice retention (Sec. 6), patent termination trigger (Sec. 10), jurisdiction/venue clause (Sec. 11).
- **Dependencies:** Relies on upstream files carrying the exact notice `Licensed under the Academic Free License version 2.0`; requires preservation of copyright/patent/trademark notices.
- **Integration role:** Acts as canonical license body referenced by SPDX-style metadata and packaging/compliance artifacts in the GLib source tree.
- **Risks:** Less common license in modern stacks; Sec. 9 “express assent” language and Sec. 11 venue terms can complicate redistribution policy.
- **Study notes:** Compare obligations vs Apache-2.0 and MIT when triaging third-party code import compatibility.

### `sources/desktop/glib/LICENSES/Apache-2.0.txt`
- **Purpose:** Canonical Apache License 2.0 text for Apache-licensed files/dependencies.
- **Important symbols/configuration:** Definitions section, patent grant/termination (Sec. 3), redistribution conditions incl. NOTICE handling (Sec. 4), trademark exclusion (Sec. 6).
- **Dependencies:** If upstream includes a `NOTICE` file, redistributors must propagate required attribution text.
- **Integration role:** Baseline permissive-with-patent license used broadly in mixed-license projects.
- **Risks:** Missing modified-file notices or NOTICE propagation is a common compliance defect.
- **Study notes:** Key interoperability anchor with LLVM exception file in this same directory.

### `sources/desktop/glib/LICENSES/CC-BY-SA-3.0.txt`
- **Purpose:** Creative Commons Attribution-ShareAlike 3.0 Unported legal code, usually for documentation/media assets.
- **Important symbols/configuration:** Attribution rules (Sec. 4(c)), ShareAlike relicense constraints for adaptations (Sec. 4(b)), anti-DRM restrictions (Sec. 4(a)/(b)).
- **Dependencies:** Requires attribution metadata (author/title/URI where supplied) and license URI/copy on redistribution.
- **Integration role:** Supports non-code artifacts that are share-alike licensed.
- **Risks:** Copyleft propagation from adaptations can conflict with desired downstream docs/media licensing; poor fit for software code.
- **Study notes:** Distinguish “Collection” vs “Adaptation” because obligations differ significantly.

### `sources/desktop/glib/LICENSES/CC0-1.0.txt`
- **Purpose:** CC0 1.0 public-domain dedication + fallback license text.
- **Important symbols/configuration:** Broad waiver (Sec. 2), fallback non-exclusive license if waiver invalid (Sec. 3), explicit no patent/trademark grant (Sec. 4(a)).
- **Dependencies:** Minimal procedural obligations; still depends on third-party rights clearance outside affirmer’s rights.
- **Integration role:** Common for test data, examples, or metadata intended for maximal reuse.
- **Risks:** Users may wrongly assume patent rights are granted; moral-rights treatment varies by jurisdiction.
- **Study notes:** Treat as “near-zero obligations,” but keep provenance records for audit trails.

### `sources/desktop/glib/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** GNU GPL v2 text with “or later” upgrade option for marked files.
- **Important symbols/configuration:** Source distribution requirements (Sec. 3), no additional restrictions (Sec. 6), patent conflict handling (Sec. 7), FSF later-version election (Sec. 9).
- **Dependencies:** Effective use depends on per-file/program header indicating “version 2 or any later version.”
- **Integration role:** Strong copyleft anchor for covered components.
- **Risks:** Viral copyleft obligations and source-offer mechanics can block proprietary redistribution paths.
- **Study notes:** Verify exact header wording in each source file to confirm “or-later” applicability.

### `sources/desktop/glib/LICENSES/LGPL-2.1-only.txt`
- **Purpose:** GNU LGPL v2.1 with fixed version (`-only`) for libraries.
- **Important symbols/configuration:** Distinguishes “work that uses the Library” vs derivative work (Sec. 5), relinking/source obligations for executables (Sec. 6), optional relicensing to GPL for a copy (Sec. 3).
- **Dependencies:** Requires distribution path that preserves user ability to relink with modified library.
- **Integration role:** Core license pattern for linkable libraries in GLib ecosystem.
- **Risks:** Static linking and incomplete object/source handoff are frequent noncompliance points.
- **Study notes:** `-only` means no automatic adoption of later LGPL versions.

### `sources/desktop/glib/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** Same LGPL v2.1 text but intended for headers/notices marked “2.1 or later.”
- **Important symbols/configuration:** Later-version election clause (Sec. 13) is operationally important for compatibility decisions.
- **Dependencies:** Must confirm upstream notice actually grants “or later”; text alone does not force it.
- **Integration role:** Provides forward-compatibility path in mixed copyleft dependency graphs.
- **Risks:** Mislabeling `-only` as `-or-later` (or vice versa) can invalidate compliance conclusions.
- **Study notes:** When dual-licensed options exist, this file can ease integration with newer LGPL/GPL ecosystems.

### `sources/desktop/glib/LICENSES/LLVM-exception.txt`
- **Purpose:** LLVM exception terms applied on top of Apache-2.0.
- **Important symbols/configuration:** Waives some Apache Sec. 4 conditions for embedded object-form output; GPLv2 conflict carve-out allows waiving conflicting Apache sections for combined software.
- **Dependencies:** Depends on Apache-2.0 base license; exception is additive/conditional.
- **Integration role:** Compatibility bridge for compiler/runtime embedding and certain GPLv2 combination scenarios.
- **Risks:** Misapplying exception beyond specified conditions (embedded object portions, combined software context).
- **Study notes:** Always evaluate together with Apache-2.0; exception text is not standalone license.

### `sources/desktop/glib/LICENSES/LicenseRef-old-glib-tests.txt`
- **Purpose:** Project-local permissive license reference for older GLib test material.
- **Important symbols/configuration:** Grants unrestricted redistribution/modification; includes broad warranty and liability disclaimer.
- **Dependencies:** No standard SPDX ID implied by text; depends on internal `LicenseRef-*` mapping.
- **Integration role:** Preserves legacy licensing for historical test files without forcing relicensing.
- **Risks:** Non-standard license text may be harder for automated scanners and downstream legal tooling.
- **Study notes:** Ensure SBOM/compliance pipeline has explicit mapping for this `LicenseRef`.

### `sources/desktop/glib/LICENSES/MIT.txt`
- **Purpose:** Template MIT license text used by MIT-licensed files/components.
- **Important symbols/configuration:** Condition is preservation of copyright + permission notice; broad warranty disclaimer.
- **Dependencies:** Requires actual copyright holder/year substitution in source headers.
- **Integration role:** Standard permissive option in the repository’s license matrix.
- **Risks:** If header placeholders are not replaced or notices dropped in redistribution, compliance weakens.
- **Study notes:** MIT is typically easy to combine, but notice retention remains mandatory.

### `sources/desktop/glib/LICENSES/MPL-1.1.txt`
- **Purpose:** Mozilla Public License 1.1 full legal text (file-level copyleft, legacy).
- **Important symbols/configuration:** Source-availability and modification notice obligations (Sec. 3.x), patent retaliation/termination (Sec. 8.2), `LEGAL` file requirements for known IP claims (Sec. 3.4), Exhibit A notice mechanics.
- **Dependencies:** Compliance depends on per-file MPL notices and required distribution metadata (`LEGAL`, change logs, notices).
- **Integration role:** Supports third-party code retained under historical MPL-1.1 terms.
- **Risks:** Legacy license complexity and compatibility concerns vs GPL-family/permissive stacks; easy to miss `LEGAL`/notice obligations.
- **Study notes:** Treat as higher-review license in import audits due to age and detailed procedural requirements.

