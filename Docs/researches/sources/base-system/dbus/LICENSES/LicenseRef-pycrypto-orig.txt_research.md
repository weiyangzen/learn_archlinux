# Research: sources/base-system/dbus/LICENSES/LicenseRef-pycrypto-orig.txt

Source group: `group-001406-1b7317aeaf15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/dbus/LICENSES/AFL-2.0.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/AFL-2.0.txt)
- Purpose: Canonical text of Academic Free License v2.0 for components in `dbus` that declare this license.
- Important symbols/configuration: Sectioned legal terms; explicit copyright/patent/source grants; attribution requirement; patent-action termination (Section 10); “section 5 intentionally omitted.”
- Dependencies: No code/runtime dependency; legal dependency on preserving notices and assent-on-distribution language.
- Integration role: Compliance artifact referenced by package metadata/SPDX mapping and source headers.
- Risks: Strong attribution/source obligations can be missed; patent litigation trigger can terminate rights; endorsement/trademark limits.
- Study notes: Compare with AFL-2.1 before reuse decisions, especially Section 10 wording.

### FILE: [sources/base-system/dbus/LICENSES/AFL-2.1.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/AFL-2.1.txt)
- Purpose: Canonical Academic Free License v2.1 text.
- Important symbols/configuration: Same broad grants as v2.0; revised patent termination clause in Section 10 (triggered by alleging the Original Work infringes a patent, with combination exception).
- Dependencies: Legal-only; depends on proper notice retention and attribution handling.
- Integration role: Supports licensing of specific files/components that use AFL-2.1 SPDX expression.
- Risks: Similar compliance burden as AFL-2.0; version confusion can cause incorrect obligations if mixed.
- Study notes: Track exact version in manifests; do not collapse AFL-2.0 and AFL-2.1 as equivalent.

### FILE: [sources/base-system/dbus/LICENSES/Apache-2.0.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/Apache-2.0.txt)
- Purpose: Full Apache License 2.0 reference text.
- Important symbols/configuration: Defined terms (`Work`, `Contribution`, `Contributor`); explicit patent grant + patent retaliation (Section 3); redistribution conditions including `NOTICE` handling (Section 4).
- Dependencies: Legal dependency on preserving license/notice text and change notices in modified files.
- Integration role: Common permissive license baseline for third-party code in the tree.
- Risks: Missing `NOTICE` propagation is a common compliance failure; patent-termination exposure if litigation is initiated.
- Study notes: When auditing, verify `NOTICE` file handling in binary/source redistribution paths.

### FILE: [sources/base-system/dbus/LICENSES/BSD-3-Clause.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/BSD-3-Clause.txt)
- Purpose: Template text for BSD 3-Clause licensed material.
- Important symbols/configuration: Three conditions (retain notices in source/binary; no endorsement using names) plus warranty disclaimer.
- Dependencies: Legal-only; requires carrying notice/disclaimer in redistributed forms.
- Integration role: Permissive-license reference used by some bundled files.
- Risks: Endorsement clause violations in marketing/docs; omitted binary redistribution notice.
- Study notes: Distinguish from BSD-2-Clause and custom BSD variants in adjacent `LicenseRef-*` files.

### FILE: [sources/base-system/dbus/LICENSES/GPL-2.0-or-later.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/GPL-2.0-or-later.txt)
- Purpose: GNU GPL v2 text with “or later” applicability context.
- Important symbols/configuration: Copyleft distribution terms; source-offer requirements for binaries (Section 3); no additional restrictions (Section 6); version-upgrade permission via “any later version” language (Section 9).
- Dependencies: Strong legal dependency on complete corresponding source availability and derivative-work licensing.
- Integration role: Governs GPL-marked components; affects compatibility of combined distributions.
- Risks: High compliance risk in binary shipping flows; license incompatibility with certain proprietary components.
- Study notes: For “or-later” expressions, verify downstream chooses GPLv2+ consistently and can fulfill source-offer obligations.

### FILE: [sources/base-system/dbus/LICENSES/LGPL-2.1-or-later.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/LGPL-2.1-or-later.txt)
- Purpose: GNU LGPL v2.1 text for library-oriented copyleft with linking allowances.
- Important symbols/configuration: Distinction between “work based on the Library” vs “work that uses the Library”; Section 6 relinking/shared-library compliance paths; option to relicense a copy under GPL (Section 3).
- Dependencies: Legal dependency on providing relinkability materials or suitable shared-library mechanism when distributing executables.
- Integration role: Typical license for library portions where non-(L)GPL applications may link under conditions.
- Risks: Frequent noncompliance around static linking/relink artifacts; misunderstanding header-derived code boundaries.
- Study notes: In packaging audits, validate how linked binaries satisfy Section 6(a–e).

### FILE: [sources/base-system/dbus/LICENSES/LicenseRef-CMakeScripts.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/LicenseRef-CMakeScripts.txt)
- Purpose: Custom license text (BSD-3-Clause-like) for CMake script material.
- Important symbols/configuration: Three BSD-style conditions + disclaimer; explicitly marked as wording variation.
- Dependencies: Legal-only; depends on preserving notice/conditions/disclaimer.
- Integration role: `LicenseRef-*` entry for SPDX when no standard identifier exactly matches wording.
- Risks: Mislabeling as plain BSD-3-Clause may be inaccurate in strict SPDX workflows.
- Study notes: Keep `LicenseRef-CMakeScripts` identifier stable across metadata and file headers.

### FILE: [sources/base-system/dbus/LICENSES/LicenseRef-GAP.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/LicenseRef-GAP.txt)
- Purpose: Very short custom permissive grant with warranty disclaimer.
- Important symbols/configuration: “Special exception” grants unlimited copy/distribute/modify if notice preserved.
- Dependencies: Legal-only; requires preserving this notice.
- Integration role: Captures non-standard upstream license text under a repository-defined SPDX `LicenseRef`.
- Risks: Ambiguity versus standard permissive licenses; tooling may not recognize obligations unless `LicenseRef` mapping is maintained.
- Study notes: Treat as custom license; avoid auto-normalizing to MIT/BSD without legal review.

### FILE: [sources/base-system/dbus/LICENSES/LicenseRef-pycrypto-orig.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/LicenseRef-pycrypto-orig.txt)
- Purpose: Minimal original pycrypto-related custom license statement.
- Important symbols/configuration: Broad permission with only local-law caveat.
- Dependencies: Legal-only; no explicit attribution/warranty clauses in this text beyond law constraints.
- Integration role: Preserves exact upstream licensing string for SPDX `LicenseRef` usage.
- Risks: Sparse terms can create interpretation uncertainty in compliance/legal review.
- Study notes: Keep exact text unchanged; document provenance when associating files with this `LicenseRef`.

### FILE: [sources/base-system/dbus/LICENSES/MIT.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/MIT.txt)
- Purpose: Standard MIT License template.
- Important symbols/configuration: Broad rights grant; sole condition is preserving copyright+permission notice; strong warranty/liability disclaimer.
- Dependencies: Legal-only; notice retention in copies/substantial portions.
- Integration role: Common permissive license reference for small utility code or imported snippets.
- Risks: Missing notice in redistributed binary/source bundles.
- Study notes: Ensure placeholders (`<year>`, `<copyright holders>`) are concretized in actual licensed files.

### FILE: [sources/base-system/dbus/LICENSES/TCL.txt](/home/sansha/Github/learn_archlinux/sources/base-system/dbus/LICENSES/TCL.txt)
- Purpose: Tcl/Tk-style permissive license text used by associated upstream components.
- Important symbols/configuration: Broad use/modify/distribute rights; allows modified files under different terms if clearly indicated; warranty/liability disclaimer; U.S. government rights clause.
- Dependencies: Legal-only; requires retaining notices and verbatim inclusion in distributions.
- Integration role: Specialized license reference for Tcl-origin material in the source tree.
- Risks: Mixed-term modifications can complicate downstream license scanning; government-use clause may require policy review in some orgs.
- Study notes: Track file-level overrides (“unless explicitly disclaimed in individual files”) during provenance audits.

