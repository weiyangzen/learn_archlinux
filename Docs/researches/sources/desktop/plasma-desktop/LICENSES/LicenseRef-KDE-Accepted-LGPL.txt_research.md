# Research: sources/desktop/plasma-desktop/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt

Source group: `group-011730-a340a533a1e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/LICENSES/BSD-3-Clause.txt`
- **Purpose:** Template text for the BSD 3-Clause permissive software license.
- **Important symbols/configuration:** Three conditions (retain notices in source/binary; no endorsement with author/contributor names) plus broad warranty/liability disclaimer.
- **Dependencies:** Requires downstream distributors to carry copyright + license text.
- **Integration role:** Canonical license body used by SPDX scanners when files declare `BSD-3-Clause`.
- **Risks:** Missing notice propagation or accidental use of contributor names in marketing can violate terms.
- **Study notes:** This is permissive (not copyleft), but attribution and non-endorsement are mandatory.

### `sources/desktop/plasma-desktop/LICENSES/CC0-1.0.txt`
- **Purpose:** Public-domain-style dedication (`CC0-1.0`) with fallback license where full waiver is not legally valid.
- **Important symbols/configuration:** Core structure is Statement of Purpose, Waiver, Public License Fallback, then limitations/disclaimers.
- **Dependencies:** No copyleft dependency; legal effect depends on local jurisdiction treatment of waivers.
- **Integration role:** Used for assets/data intended for maximal reuse with minimal obligations.
- **Risks:** Users may incorrectly assume patent/trademark grants (explicitly not granted); third-party rights can still exist.
- **Study notes:** CC0 removes most copyright friction, but does not clear all non-copyright rights.

### `sources/desktop/plasma-desktop/LICENSES/GFDL-1.2-or-later.txt`
- **Purpose:** GNU Free Documentation License for manuals/docs, with upgrade path to later GFDL versions.
- **Important symbols/configuration:** Invariant Sections, Cover Texts, Transparent vs Opaque copies, modification/history preservation requirements.
- **Dependencies:** Depends on document metadata (license notice, invariant section declarations) to determine obligations.
- **Integration role:** License option for documentation content, not normal code.
- **Risks:** Easy compliance failures around cover texts, invariant sections, and source/transparent-copy distribution.
- **Study notes:** Strong copyleft for docs; operationally heavier than code-focused permissive licenses.

### `sources/desktop/plasma-desktop/LICENSES/GPL-2.0-only.txt`
- **Purpose:** GNU GPL v2 with version pinned to v2 only.
- **Important symbols/configuration:** Source distribution requirements, derivative-work copyleft, no additional restrictions, patent conflict handling.
- **Dependencies:** Distribution of binaries requires corresponding source (or valid offer path per section 3).
- **Integration role:** Canonical text for SPDX `GPL-2.0-only`.
- **Risks:** Mixing with incompatible licenses; confusion between “only” vs “or later” can change legal options.
- **Study notes:** v2 lacks some explicit mechanisms present in GPLv3 (e.g., anti-tivoization language).

### `sources/desktop/plasma-desktop/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** Same GPL v2 text, but licensing intent allows choosing GPLv2 or later FSF-published versions.
- **Important symbols/configuration:** Filename/identifier encodes upgrade permission (`or-later`) rather than body text differences.
- **Dependencies:** Downstream can elect later GPL versions for redistribution/compliance strategy.
- **Integration role:** SPDX anchor for `GPL-2.0-or-later`.
- **Risks:** Treating it as `-only` can over-restrict; treating `-only` files as `-or-later` can over-grant.
- **Study notes:** In this repo pattern, semantic distinction is primarily in license ID selection.

### `sources/desktop/plasma-desktop/LICENSES/GPL-3.0-only.txt`
- **Purpose:** GNU GPL v3, pinned to version 3 only.
- **Important symbols/configuration:** Explicit anti-circumvention clause, installation information for user products, patent license/retaliation structure, section 7 additional terms framework.
- **Dependencies:** Copyleft obligations plus source conveyance and notice preservation.
- **Integration role:** SPDX source for `GPL-3.0-only`.
- **Risks:** Noncompliance around installation information or additional restrictions in distribution terms.
- **Study notes:** More explicit patent/device provisions than GPLv2.

### `sources/desktop/plasma-desktop/LICENSES/LGPL-2.0-only.txt`
- **Purpose:** GNU Library GPL v2 (pre-“Lesser” rename), pinned to v2 only.
- **Important symbols/configuration:** Allows proprietary applications to link under conditions; relinkability/object-code obligations; option to relicense specific copy to GPL.
- **Dependencies:** Relies on providing library source and, for some distribution modes, relinkable materials.
- **Integration role:** Legacy LGPL form for older library components.
- **Risks:** Static linking distribution without relink path can breach terms.
- **Study notes:** Terminology is older (“Library GPL”), but obligations are library-copyleft style.

### `sources/desktop/plasma-desktop/LICENSES/LGPL-2.0-or-later.txt`
- **Purpose:** Same LGPL v2 text with “or later” upgrade permission.
- **Important symbols/configuration:** Version-flexibility is conveyed by file/license identifier, not body differences.
- **Dependencies:** Downstream may adopt later LGPL versions for compatibility.
- **Integration role:** SPDX `LGPL-2.0-or-later` reference body.
- **Risks:** Misclassification against `-only` can alter permitted relicensing and compatibility decisions.
- **Study notes:** Treat as legally distinct from `LGPL-2.0-only` despite identical prose.

### `sources/desktop/plasma-desktop/LICENSES/LGPL-2.1-only.txt`
- **Purpose:** GNU LGPL v2.1, pinned.
- **Important symbols/configuration:** Clarifies linking allowances and shared-library mechanism option; preserves ability to use in non-free applications with conditions.
- **Dependencies:** Requires source/object/relink compliance paths depending on conveyance method.
- **Integration role:** Common library license text for older KDE/Qt-adjacent ecosystem components.
- **Risks:** Failing to provide relinkable artifacts or notices when distributing combined executables.
- **Study notes:** v2.1 is often the practical baseline for legacy C/C++ libs.

### `sources/desktop/plasma-desktop/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** LGPL v2.1 with later-version option.
- **Important symbols/configuration:** Legal flexibility to move to later LGPL versions; operational terms otherwise mirror v2.1 body.
- **Dependencies:** Depends on downstream choosing a specific version path when compatibility issues arise.
- **Integration role:** SPDX `LGPL-2.1-or-later` canonical text.
- **Risks:** Tooling or humans collapsing this into `-only` can block intended compatibility paths.
- **Study notes:** Filename-level metadata is critical for correct compliance interpretation.

### `sources/desktop/plasma-desktop/LICENSES/LGPL-3.0-only.txt`
- **Purpose:** GNU LGPL v3, which layers extra permissions on top of GPLv3.
- **Important symbols/configuration:** Defines Application/Combined Work/Minimal Corresponding Source; requires notices plus either relinkable source path or suitable shared-library mechanism.
- **Dependencies:** Explicitly depends on GPLv3 terms (“incorporates GPLv3 supplemented by additional permissions”).
- **Integration role:** Library-copyleft option for GPLv3-era components needing non-(L)GPL application linking.
- **Risks:** Missing GNU GPL copy, missing combined-work obligations, or incorrect installation information handling.
- **Study notes:** Read together with GPLv3; this text is not standalone in practice.

### `sources/desktop/plasma-desktop/LICENSES/LicenseRef-KDE-Accepted-GPL.txt`
- **Purpose:** KDE-specific license reference extending GPLv3-or-later selection via KDE e.V. proxy acceptance.
- **Important symbols/configuration:** “Later versions accepted by KDE e.V. membership” as Section 14 proxy mechanism.
- **Dependencies:** Depends on GPLv3 baseline and KDE governance process for later-version acceptance.
- **Integration role:** Custom `LicenseRef-*` entry for SPDX/REUSE when standard identifiers do not capture KDE proxy wording.
- **Risks:** External consumers may misread as plain GPL-3.0-or-later and ignore proxy nuance.
- **Study notes:** Governance-linked license evolution is the key differentiator.

### `sources/desktop/plasma-desktop/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt`
- **Purpose:** KDE-specific LGPL counterpart using KDE e.V. as proxy for later accepted versions.
- **Important symbols/configuration:** Proxy clause references LGPLv3 section 6.
- **Dependencies:** Depends on LGPLv3 baseline and KDE membership decisions.
- **Integration role:** Custom SPDX `LicenseRef` to encode KDE-specific “accepted later versions” policy.
- **Risks:** Ambiguity for downstream legal tooling if `LicenseRef` mapping is not documented in compliance pipeline.
- **Study notes:** Same pattern as KDE-Accepted-GPL, but for LGPL lineage.

### `sources/desktop/plasma-desktop/LICENSES/LicenseRef-synaptics.txt`
- **Purpose:** Short permissive license (X11/MIT-style variant) historically tied to Synaptics/Red Hat code.
- **Important symbols/configuration:** Permission grant to use/copy/modify/distribute/sell; required notice retention; non-endorsement (“name of Red Hat” restriction); warranty disclaimer.
- **Dependencies:** No copyleft dependency; only notice + attribution preservation.
- **Integration role:** Captures non-standard legacy license text under `LicenseRef`.
- **Risks:** Advertising/publicity use of Red Hat name without permission; omission of notice in supporting docs.
- **Study notes:** Functionally permissive, but not byte-identical to canonical MIT text.

### `sources/desktop/plasma-desktop/LICENSES/Unicode-DFS-2016.txt`
- **Purpose:** Unicode Data Files and Software License (`Unicode-DFS-2016`) for Unicode/CLDR/ICU-related material.
- **Important symbols/configuration:** Defines scope of “Data Files” and “Software” via specific Unicode/ICU URLs; permits broad use with notice retention; disclaims warranties/liability; restricts name-based promotion.
- **Dependencies:** Requires inclusion of copyright+permission notice in copies or associated documentation.
- **Integration role:** Necessary when repository includes Unicode-derived data tables/code.
- **Risks:** Scope confusion (what content is covered vs excluded, e.g., PDF charts); missed notice propagation in redistributed data artifacts.
- **Study notes:** Treat as permissive data/software license with explicit provenance boundaries.

