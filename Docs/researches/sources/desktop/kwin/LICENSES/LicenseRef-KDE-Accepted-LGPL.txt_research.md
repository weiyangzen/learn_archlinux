# Research: sources/desktop/kwin/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt

Source group: `group-010882-c56e8fbf2ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/LICENSES/BSD-3-Clause.txt`
- **Purpose:** Canonical BSD-3-Clause text for permissive components.
- **Important symbols/configuration:** 3 conditions (retain notice in source, reproduce notice in binary docs, no endorsement using author/contributor names) plus full warranty/liability disclaimer.
- **Dependencies:** Self-contained license; no copyleft inheritance rules.
- **Integration role:** Used when files are tagged as BSD-3-Clause (typically via SPDX metadata elsewhere).
- **Risks:** Missing notice propagation in binary distributions; accidental marketing use of contributor names.
- **Study notes:** Treat as low-friction permissive license but verify attribution retention in packaging.

## `sources/desktop/kwin/LICENSES/CC0-1.0.txt`
- **Purpose:** Public-domain dedication (with fallback permissive license) for data/assets/text.
- **Important symbols/configuration:** Waiver of copyright/related rights; fallback royalty-free license if waiver invalid; explicit exclusions for patents/trademarks.
- **Dependencies:** Self-contained legal instrument from Creative Commons.
- **Integration role:** Supports nearly unrestricted reuse of covered non-code materials.
- **Risks:** Teams may over-assume patent/trademark grants (not included); jurisdictional variance on waiver effectiveness.
- **Study notes:** Confirm where CC0 is used; keep provenance clear for downstream legal review.

## `sources/desktop/kwin/LICENSES/GPL-2.0-only.txt`
- **Purpose:** Strong copyleft license fixed to GPL v2 only.
- **Important symbols/configuration:** Source-offer requirements for binaries, copyleft on derivative works, no additional restrictions, warranty disclaimer.
- **Dependencies:** GPLv2 text only; no automatic upgrade path.
- **Integration role:** Governs files explicitly marked `GPL-2.0-only`.
- **Risks:** Incompatibility with code requiring GPLv3+ terms; binary distribution compliance burden.
- **Study notes:** Watch SPDX precision: `-only` materially changes compatibility outcomes.

## `sources/desktop/kwin/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** GPL v2 baseline with option to adopt later FSF GPL versions.
- **Important symbols/configuration:** Same core GPLv2 obligations, plus “or later” relicensing flexibility.
- **Dependencies:** Future GPL versions may be selected by downstream.
- **Integration role:** Improves long-term compatibility versus `GPL-2.0-only`.
- **Risks:** Mixed-license projects can mis-handle upgrade choices if SPDX tags are inconsistent.
- **Study notes:** Differentiate policy decisions (stay at v2 vs opt into later) in release documentation.

## `sources/desktop/kwin/LICENSES/GPL-3.0-only.txt`
- **Purpose:** Strong copyleft fixed to GPL v3 only.
- **Important symbols/configuration:** Anti-tivoization/installation-info rules, patent clauses, anti-additional-restrictions, termination/reinstatement model.
- **Dependencies:** GPLv3 text only.
- **Integration role:** Used for components needing GPLv3 protections without later-version proxy.
- **Risks:** Compatibility issues with GPLv2-only dependencies; device-distribution obligations may be missed.
- **Study notes:** For distributed binaries, verify Corresponding Source + Installation Information pathways.

## `sources/desktop/kwin/LICENSES/GPL-3.0-or-later.txt`
- **Purpose:** GPL v3 with optional later-version adoption.
- **Important symbols/configuration:** GPLv3 obligations plus upgrade flexibility via “or later”.
- **Dependencies:** Potential future GPL versions.
- **Integration role:** Future-proofs copyleft licensing in evolving ecosystems.
- **Risks:** Downstream may unexpectedly choose later terms; policy ambiguity if not documented.
- **Study notes:** Keep SPDX tags and contributor guidance explicit about acceptable upgrade choices.

## `sources/desktop/kwin/LICENSES/LGPL-2.0-only.txt`
- **Purpose:** Legacy weak-copyleft library license fixed to LGPL v2.0.
- **Important symbols/configuration:** Allows proprietary linking under conditions; requires relinkability/object files or equivalent compliance route.
- **Dependencies:** Tied to GPLv2 family semantics.
- **Integration role:** For older library code intended for broader linking use.
- **Risks:** Complex compliance around static linking and object file availability.
- **Study notes:** Check build/distribution model (shared vs static) against Section 6 obligations.

## `sources/desktop/kwin/LICENSES/LGPL-2.0-or-later.txt`
- **Purpose:** LGPL v2.0 baseline with later-version option.
- **Important symbols/configuration:** Weak copyleft + “or later” upgrade flexibility.
- **Dependencies:** Later LGPL/GPL family versions possible depending on downstream choice.
- **Integration role:** Better compatibility over time for library-style components.
- **Risks:** Ambiguity if consumers assume fixed version; same relinkability compliance pitfalls.
- **Study notes:** Audit SPDX tags carefully where both `2.0-only` and `2.0-or-later` coexist.

## `sources/desktop/kwin/LICENSES/LGPL-2.1-only.txt`
- **Purpose:** Weak-copyleft library license fixed to LGPL v2.1.
- **Important symbols/configuration:** Clarified shared-library option in Section 6; relinking rights preserved for users.
- **Dependencies:** LGPLv2.1 text only.
- **Integration role:** Common for mature C/C++ libraries balancing openness and adoption.
- **Risks:** Noncompliance for static links or missing relink materials; confusion with LGPL-2.0 terms.
- **Study notes:** Verify distribution artifacts enable user replacement of modified library.

## `sources/desktop/kwin/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** LGPL v2.1 with optional newer versions.
- **Important symbols/configuration:** LGPL weak-copyleft duties plus forward compatibility.
- **Dependencies:** Future LGPL/GPL ecosystem changes may apply if chosen.
- **Integration role:** Practical default for libraries that want broad compatibility and longevity.
- **Risks:** Mixed-version interpretation across downstream packagers.
- **Study notes:** Document chosen effective version in release/legal notes when needed.

## `sources/desktop/kwin/LICENSES/LGPL-3.0-only.txt`
- **Purpose:** LGPL v3 fixed version for libraries/interfaces with modern copyleft terms.
- **Important symbols/configuration:** Incorporates GPLv3 terms plus LGPL-specific additional permissions (Combined Work, Minimal Corresponding Source, Corresponding Application Code).
- **Dependencies:** Explicitly depends on GPLv3 text and concepts.
- **Integration role:** Enables proprietary/non-(L)GPL applications to link while preserving user modification rights for library portions.
- **Risks:** Higher compliance complexity for combined works and installation info scenarios.
- **Study notes:** For binaries, validate whether compliance path is via shared-library mechanism or full relinkable source/app code path.

## `sources/desktop/kwin/LICENSES/LicenseRef-KDE-Accepted-GPL.txt`
- **Purpose:** KDE-specific proxy clause extending GPLv3 “or later” selection to versions accepted by KDE e.V.
- **Important symbols/configuration:** Uses GPLv3 Section 14 proxy mechanism; KDE membership acts as acceptance authority.
- **Dependencies:** Depends on GPLv3 legal framework.
- **Integration role:** Standardized KDE licensing policy hook for future GPL acceptance decisions.
- **Risks:** Tooling may not fully understand custom `LicenseRef-*`; requires clear SPDX/REUSE mapping.
- **Study notes:** Ensure compliance tools are configured to treat this LicenseRef as intentional, not unknown noise.

## `sources/desktop/kwin/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt`
- **Purpose:** KDE-specific proxy clause for LGPLv3+ acceptance via KDE e.V.
- **Important symbols/configuration:** References LGPLv3 Section 6 proxy concept for later-version acceptance.
- **Dependencies:** Depends on LGPLv3/GPLv3 structure.
- **Integration role:** Mirrors KDE policy for LGPL-governed components.
- **Risks:** Same custom-license-ref tooling gaps; potential confusion with plain `LGPL-3.0-or-later`.
- **Study notes:** Keep policy docs aligned so contributors know when to use LicenseRef vs standard SPDX IDs.

## `sources/desktop/kwin/LICENSES/MIT.txt`
- **Purpose:** Canonical MIT permissive license text.
- **Important symbols/configuration:** Broad grant (use/copy/modify/distribute/sublicense/sell), mandatory notice inclusion, full warranty/liability disclaimer.
- **Dependencies:** Self-contained permissive license.
- **Integration role:** Common for utility code where maximal reuse is desired.
- **Risks:** Lost attribution notice in redistributed binaries/sources.
- **Study notes:** Compliance is straightforward; main check is preserving license text in all substantial copies.

