# Research: sources/desktop/powerdevil/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt

Source group: `group-013208-3f3b0c09a677`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/LICENSES/BSD-2-Clause.txt`
- **Purpose:** Canonical 2-clause BSD license text for permissive components.
- **Important symbols/configuration:** Placeholder tokens `<year>` and `<owner>` must be replaced in source headers/notices.
- **Dependencies:** No code/runtime dependency; legal-text dependency for compliance workflows.
- **Integration role:** Used as reference license body for SPDX `BSD-2-Clause` in repo licensing metadata/distribution artifacts.
- **Risks:** Missing notice reproduction in source/binary distributions causes non-compliance.
- **Study notes:** Key obligations are retention of copyright notice + disclaimer; no copyleft effect.

### FILE: `sources/desktop/powerdevil/LICENSES/BSD-3-Clause.txt`
- **Purpose:** Canonical 3-clause BSD text (adds non-endorsement condition).
- **Important symbols/configuration:** `<year>`, `<owner>` placeholders; clause 3 forbids name-based endorsement without permission.
- **Dependencies:** Legal/compliance only.
- **Integration role:** SPDX `BSD-3-Clause` reference text for components or vendored snippets under this license.
- **Risks:** Marketing/docs using contributor names can violate clause 3.
- **Study notes:** Same permissive base as BSD-2, with one extra restriction.

### FILE: `sources/desktop/powerdevil/LICENSES/CC0-1.0.txt`
- **Purpose:** Public-domain-style dedication fallback license for content/data.
- **Important symbols/configuration:** Structured sections: Waiver, Public License Fallback, Limitations/Disclaimers.
- **Dependencies:** Legal-text dependency; often used with assets, test data, docs, or metadata.
- **Integration role:** SPDX `CC0-1.0` full text for attribution/compliance exports.
- **Risks:** Jurisdictional limits on full waiver; fallback license section is critical.
- **Study notes:** Strongest reuse freedom among files here; includes explicit no-warranty and no patent/trademark grant language.

### FILE: `sources/desktop/powerdevil/LICENSES/GPL-2.0-only.txt`
- **Purpose:** Full GPLv2 text with version fixed to v2 only.
- **Important symbols/configuration:** Core obligations in sections 1–3 (source availability, same-license redistribution).
- **Dependencies:** Legal/compliance; downstream redistribution process must support source-offer mechanics.
- **Integration role:** SPDX `GPL-2.0-only` reference for copylefted code portions.
- **Risks:** Incompatibility with proprietary redistribution models; missed source-offer obligations are high-risk.
- **Study notes:** “Only” narrows relicensing flexibility versus “or-later”.

### FILE: `sources/desktop/powerdevil/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** GPLv2 baseline with SPDX intent allowing later GPL versions.
- **Important symbols/configuration:** Filename semantics (`-or-later`) are the key config signal, not major body-text differences.
- **Dependencies:** Same operational obligations as GPLv2 unless a later version is chosen.
- **Integration role:** SPDX `GPL-2.0-or-later` for components where forward GPL upgrade is permitted.
- **Risks:** Mixing `-only` and `-or-later` dependencies can create compatibility analysis complexity.
- **Study notes:** Track SPDX expression precisely in metadata; the filename matters for legal meaning.

### FILE: `sources/desktop/powerdevil/LICENSES/GPL-3.0-only.txt`
- **Purpose:** Full GPLv3 text, fixed to version 3 only.
- **Important symbols/configuration:** Adds anti-tivoization, explicit patent provisions, and installation-information requirements for User Products.
- **Dependencies:** Legal/compliance plus distribution tooling capable of shipping corresponding source/install info where required.
- **Integration role:** SPDX `GPL-3.0-only` license body for strong copyleft modules.
- **Risks:** Device/appliance distributions can trigger extra obligations beyond GPLv2-era expectations.
- **Study notes:** Review sections 6, 11, 14 for most practical compliance impact.

### FILE: `sources/desktop/powerdevil/LICENSES/GPL-3.0-or-later.txt`
- **Purpose:** GPLv3 text with future-version opt-in via SPDX `-or-later`.
- **Important symbols/configuration:** Version-proxy/future-version logic (GPLv3 section 14) is central; filename encodes relicensing latitude.
- **Dependencies:** Same as GPLv3, with optional future FSF version adoption.
- **Integration role:** Reference text for `GPL-3.0-or-later` notices in code and packaging.
- **Risks:** Later-version adoption decisions need project governance and compatibility checks.
- **Study notes:** Keep distinction between `-only` and `-or-later` consistent across headers and SBOM.

### FILE: `sources/desktop/powerdevil/LICENSES/LGPL-2.0-only.txt`
- **Purpose:** GNU Library GPL v2 (historical predecessor to LGPL naming), fixed version.
- **Important symbols/configuration:** Defines “work that uses the library” vs derivative/linked work; relinking/object file obligations.
- **Dependencies:** Compliance process for dynamic/static linking scenarios.
- **Integration role:** SPDX `LGPL-2.0-only` text for legacy library-licensed code.
- **Risks:** Static linking distribution can require object files/materials for relinking.
- **Study notes:** Terminology differs from newer LGPL but intent is similar: weaker copyleft for libraries.

### FILE: `sources/desktop/powerdevil/LICENSES/LGPL-2.0-or-later.txt`
- **Purpose:** Same LGPL-2.0 legal base with later-version option encoded by filename.
- **Important symbols/configuration:** `-or-later` semantic is metadata-critical; body is the same legal version text.
- **Dependencies:** Same linking/distribution obligations as LGPL-2.0 unless upgraded by recipient/distributor choice.
- **Integration role:** SPDX `LGPL-2.0-or-later` reference.
- **Risks:** License-expression drift (`only` vs `or-later`) can break automated compliance matching.
- **Study notes:** Treat SPDX expression as first-class data in manifests and headers.

### FILE: `sources/desktop/powerdevil/LICENSES/LGPL-2.1-only.txt`
- **Purpose:** LGPL v2.1 text, fixed to that version.
- **Important symbols/configuration:** Clarifies shared-library mechanism option in section 6 and relinking rights.
- **Dependencies:** Build/distribution architecture (shared vs static) affects compliance burden.
- **Integration role:** SPDX `LGPL-2.1-only` full text for library components.
- **Risks:** Non-compliant static linking distributions are common failure mode.
- **Study notes:** LGPL-2.1 is widely used in C/C++ ecosystems; linker strategy must be documented.

### FILE: `sources/desktop/powerdevil/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** LGPL v2.1 baseline with option to use later LGPL versions.
- **Important symbols/configuration:** Filename expresses `or-later`; body is LGPL-2.1 terms.
- **Dependencies:** Same as LGPL-2.1, with optional forward migration in combined-license analysis.
- **Integration role:** SPDX `LGPL-2.1-or-later` reference text for headers/compliance exports.
- **Risks:** Ambiguous or inconsistent SPDX tags across files can cause false compliance results.
- **Study notes:** Keep this distinct from `LGPL-3.0-*`; obligations differ materially.

### FILE: `sources/desktop/powerdevil/LICENSES/LGPL-3.0-only.txt`
- **Purpose:** LGPLv3 text (built on GPLv3 plus additional permissions), version-locked.
- **Important symbols/configuration:** Key constructs: `Application`, `Combined Work`, `Minimal Corresponding Source`, `Corresponding Application Code`.
- **Dependencies:** Compliance workflow must handle combined-work source/code disclosure pathways.
- **Integration role:** SPDX `LGPL-3.0-only` reference for modern weak-copyleft libraries.
- **Risks:** Combined-work distribution without required notices/source paths can violate sections 3–4.
- **Study notes:** Understand option 4d0 vs 4d1 (relinkable source path vs suitable shared-library mechanism).

### FILE: `sources/desktop/powerdevil/LICENSES/LicenseRef-KDE-Accepted-GPL.txt`
- **Purpose:** KDE-specific license reference snippet extending GPLv3 “or later” choice to versions accepted by KDE e.V. proxy.
- **Important symbols/configuration:** Uses custom SPDX-like `LicenseRef-*`; proxy mechanism cites GPLv3 section 14.
- **Dependencies:** Depends on GPLv3 framework plus KDE governance decisions.
- **Integration role:** Project-specific policy text for files using KDE-accepted future GPL versions.
- **Risks:** Tooling may not recognize `LicenseRef-*` unless custom mapping is configured.
- **Study notes:** This is not a standalone full license; it is a project policy extension clause.

### FILE: `sources/desktop/powerdevil/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt`
- **Purpose:** KDE-specific LGPLv3 proxy clause parallel to previous file.
- **Important symbols/configuration:** References LGPLv3 section 6 proxy decision by KDE e.V.
- **Dependencies:** Depends on LGPLv3 base terms and KDE membership-approved successor policy.
- **Integration role:** Custom license reference for KDE-governed future-version acceptance.
- **Risks:** Same tooling risk as other `LicenseRef-*`; may need explicit license list integration.
- **Study notes:** Intended to preserve forward-compatibility under KDE-controlled proxy rather than FSF-only future versions.

### FILE: `sources/desktop/powerdevil/LICENSES/MIT.txt`
- **Purpose:** Canonical MIT permissive license template.
- **Important symbols/configuration:** `<year>` and `<copyright holders>` placeholders; requires notice inclusion.
- **Dependencies:** Legal/compliance only.
- **Integration role:** SPDX `MIT` full text for permissive files/components.
- **Risks:** Forgetting to include license notice in substantial portions is the primary compliance gap.
- **Study notes:** Minimal obligations, broad reuse rights, explicit no-warranty/liability disclaimer.

