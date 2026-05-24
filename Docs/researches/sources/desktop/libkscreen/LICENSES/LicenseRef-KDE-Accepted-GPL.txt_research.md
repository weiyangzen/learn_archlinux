# Research: sources/desktop/libkscreen/LICENSES/LicenseRef-KDE-Accepted-GPL.txt

Source group: `group-011466-bdecf7714ce8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/libkscreen/LICENSES/CC0-1.0.txt`
- **Purpose**: Stores full CC0 1.0 Universal legal text so the repo can reference/publicly include a public-domain-style dedication fallback license.
- **Important symbols/config**: Core legal constructs are `Statement of Purpose`, `Waiver` (Section 2), `Public License Fallback` (Section 3), and `Limitations and Disclaimers` (Section 4).
- **Dependencies**: No code/runtime dependency; depends on legal interpretation in applicable jurisdictions.
- **Integration role**: Used by SPDX/REUSE-style license tagging when some files are marked `CC0-1.0`; enables complete source distribution with required license text present.
- **Risks**: Confusing CC0 with patent/trademark grant (explicitly not granted); assuming third-party rights are cleared (explicitly disclaimed).
- **Study notes**: Distinguish “waiver where possible” from fallback license where waiver is invalid.

## `sources/desktop/libkscreen/LICENSES/GPL-2.0-only.txt`
- **Purpose**: Canonical GNU GPL v2 text for files/projects licensed strictly under version 2 only.
- **Important symbols/config**: “Version 2 only” is encoded by filename/identifier, not by custom text changes; key obligations are source availability, copyleft on derivatives, and no additional restrictions.
- **Dependencies**: Legal dependency on GPLv2 terms; distribution workflows must support source-offer requirements.
- **Integration role**: Compliance artifact for files tagged `GPL-2.0-only`; used by scanners, packagers, and downstream redistributors.
- **Risks**: Misapplying “or later” rights; incompatibility mistakes when combining with code under licenses requiring newer GPL terms.
- **Study notes**: The body text is generic GPLv2; policy difference comes from SPDX selector `-only`.

## `sources/desktop/libkscreen/LICENSES/GPL-2.0-or-later.txt`
- **Purpose**: Same GNU GPL v2 legal text, but intended for “v2 or any later FSF version” licensing.
- **Important symbols/config**: Filename maps to SPDX `GPL-2.0-or-later`; Section 9 grants option to follow later GPL versions.
- **Dependencies**: Same legal/distribution mechanics as GPLv2, plus downstream may elect GPLv3+ terms.
- **Integration role**: Enables more compatibility flexibility for derivative/combined works than `GPL-2.0-only`.
- **Risks**: Treating it as `-only` and blocking valid downstream relicensing choices; policy ambiguity if headers and SPDX tags conflict.
- **Study notes**: Practical difference from previous file is licensing intent metadata, not license prose.

## `sources/desktop/libkscreen/LICENSES/GPL-3.0-only.txt`
- **Purpose**: Canonical GNU GPL v3 text for components locked to GPL version 3 only.
- **Important symbols/config**: Adds explicit patent terms, anti-tivoization/user-product installation info, anti-DRM circumvention protections, and additional-terms framework (Section 7).
- **Dependencies**: Legal dependency on GPLv3 compliance in distribution pipelines, especially for object-code conveyance and corresponding source obligations.
- **Integration role**: Reference text for any files tagged `GPL-3.0-only`; required for complete license notice distribution.
- **Risks**: Missing installation-information duties for user products; incompatibility assumptions when mixing with GPLv2-only material.
- **Study notes**: Compare Sections 6/11 with GPLv2 to understand stricter device/patent posture.

## `sources/desktop/libkscreen/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose**: GNU LGPL v2.1 text for library components permitting broader linking (including by non-(L)GPL software) under conditions.
- **Important symbols/config**: Distinguishes “work based on the library” vs “work that uses the library”; Section 6 defines relinking/shared-library compliance paths.
- **Dependencies**: Build/distribution process must preserve ability to relink/replace library (object files or suitable shared linking path).
- **Integration role**: Typical for reusable library surfaces in KDE stack; allows wider ecosystem consumption while preserving library freedom.
- **Risks**: Static linking distribution without required relink materials; misunderstanding header/macro derivative boundaries.
- **Study notes**: Section 6 compliance mechanics are operationally the most important for packagers.

## `sources/desktop/libkscreen/LICENSES/LicenseRef-KDE-Accepted-GPL.txt`
- **Purpose**: KDE-specific GPL notice variant implementing a proxy mechanism for accepting future GPL versions via KDE e.V.
- **Important symbols/config**: Custom `LicenseRef` semantics: “GPL v3 or later version accepted by KDE e.V. membership” (Section 14 proxy concept).
- **Dependencies**: Depends on external governance decisions by KDE e.V. membership, not only FSF publication.
- **Integration role**: Supports KDE project policy for future-license-version acceptance while staying aligned with GPLv3 framework.
- **Risks**: Tooling may mishandle non-standard `LicenseRef`; downstream may misread it as plain `GPL-3.0-or-later`.
- **Study notes**: Must keep this text synchronized with SPDX/custom-license mapping in project metadata to avoid compliance scanner false positives.

