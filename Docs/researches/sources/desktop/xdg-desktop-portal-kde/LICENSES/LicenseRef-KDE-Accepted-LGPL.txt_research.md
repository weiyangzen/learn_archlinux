# Research: sources/desktop/xdg-desktop-portal-kde/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt

Source group: `group-017675-60a0fe6f0719`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-kde/LICENSES/BSD-2-Clause.txt`
- **Purpose:** Canonical BSD-2-Clause license text for permissive-licensed components.
- **Important symbols/configuration:** Placeholder fields (`<year>`, `<owner>`) indicate this is a template/legal text copy, not component-specific attribution.
- **Dependencies:** Used by SPDX-style license identifiers in source headers and packaging metadata.
- **Integration role:** Satisfies license-text inclusion requirements in a `LICENSES/` directory (typical REUSE/KDE practice).
- **Risks:** If files claim `BSD-2-Clause` but notices/attribution are missing in source or release artifacts, redistribution compliance risk.
- **Study notes:** Core obligations are preservation of copyright/license notice in source and binary distributions.

### `sources/desktop/xdg-desktop-portal-kde/LICENSES/CC0-1.0.txt`
- **Purpose:** Full CC0 1.0 Universal dedication text for public-domain-style assets/data.
- **Important symbols/configuration:** Defines waiver + fallback license model; explicit limitations (no patent/trademark grant).
- **Dependencies:** Referenced by files marked `CC0-1.0` in SPDX metadata.
- **Integration role:** Enables low-friction reuse of non-code artifacts (docs, metadata, test data) while retaining explicit legal text.
- **Risks:** CC0 may be unsuitable for some code-policy regimes; waiver effectiveness varies by jurisdiction (fallback license mitigates but does not remove policy concerns).
- **Study notes:** Distinguish from permissive software licenses: broad rights grant, but separate patent/trademark handling.

### `sources/desktop/xdg-desktop-portal-kde/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** Copyleft GNU GPL v2 text with “or later” upgrade path.
- **Important symbols/configuration:** Redistribution conditions for source/object code, derivative works, and no additional restrictions; warranty disclaimer.
- **Dependencies:** Tied to SPDX expression `GPL-2.0-or-later`.
- **Integration role:** Governs strong-copyleft portions; inclusion here ensures downstreams can access exact license terms.
- **Risks:** License-compatibility conflicts with proprietary/non-compatible dependencies; source-offer obligations for binary redistribution.
- **Study notes:** “or later” materially changes compatibility analysis versus `-only` licenses.

### `sources/desktop/xdg-desktop-portal-kde/LICENSES/LGPL-2.0-or-later.txt`
- **Purpose:** GNU Library GPL v2 (legacy LGPL line) with “or later” option.
- **Important symbols/configuration:** Distinguishes “work based on library” vs “work that uses library”; relinking/object-file obligations.
- **Dependencies:** Referenced by SPDX `LGPL-2.0-or-later`.
- **Integration role:** Supports copyleft library use with weaker constraints than GPL for linked applications.
- **Risks:** Historical wording can be misunderstood relative to LGPL-2.1/3.0; distribution workflows must preserve relinking rights where required.
- **Study notes:** Treat as older LGPL family text; confirm exact SPDX expression per file to avoid accidental over/under-constraint.

### `sources/desktop/xdg-desktop-portal-kde/LICENSES/LGPL-2.1-only.txt`
- **Purpose:** GNU Lesser GPL v2.1 exact-version text.
- **Important symbols/configuration:** “only” fixes version to 2.1 (no automatic later-version adoption unless separately stated).
- **Dependencies:** Referenced by SPDX `LGPL-2.1-only`.
- **Integration role:** Common legacy library license for compatibility with mixed open/proprietary linking models.
- **Risks:** Version pinning can reduce compatibility compared with `or-later`; packaging must satisfy notice/copy and relinking-related conditions.
- **Study notes:** Do not conflate with `LGPL-2.1-or-later`; SPDX suffix is legally significant.

### `sources/desktop/xdg-desktop-portal-kde/LICENSES/LGPL-3.0-only.txt`
- **Purpose:** GNU LGPL v3 text (fixed to v3).
- **Important symbols/configuration:** Defines `Application`, `Combined Work`, `Minimal Corresponding Source`, and installation-information triggers via GPLv3 linkage.
- **Dependencies:** Referenced by SPDX `LGPL-3.0-only`; also conceptually depends on GPLv3 terms incorporated by reference.
- **Integration role:** Modern LGPL framework for libraries with explicit combined-work conveyance rules.
- **Risks:** Anti-tivoization/installation-information obligations can affect appliance/distribution scenarios; “only” restricts version flexibility.
- **Study notes:** Pay attention to section 4 options (relinkable source path vs suitable shared-library mechanism).

### `sources/desktop/xdg-desktop-portal-kde/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt`
- **Purpose:** KDE-specific license reference extending LGPLv3-or-later selection via KDE e.V. proxy acceptance.
- **Important symbols/configuration:** Non-standard SPDX-style `LicenseRef-*`; proxy mechanism maps to LGPLv3 §6 future-version acceptance.
- **Dependencies:** Depends on KDE governance process (membership-accepted future LGPL versions).
- **Integration role:** Lets KDE projects track future LGPL revisions without immediate per-file relicensing edits.
- **Risks:** Nonstandard license ref may confuse external compliance tooling unless `LicenseRef-KDE-Accepted-LGPL` mapping is configured.
- **Study notes:** Ensure scanners and SBOM pipelines preserve custom `LicenseRef` semantics.

### `sources/desktop/xdg-desktop-portal-kde/LICENSES/MIT.txt`
- **Purpose:** Canonical MIT permissive license text.
- **Important symbols/configuration:** Placeholder attribution fields (`<year>`, `<copyright holders>`); notice-preservation + warranty disclaimer.
- **Dependencies:** Referenced by SPDX `MIT`.
- **Integration role:** Covers permissive components and simplifies reuse/redistribution within mixed-license repository.
- **Risks:** Missing attribution propagation in redistributed binaries/docs is the primary compliance failure mode.
- **Study notes:** MIT is permissive but still requires carrying copyright/permission text.



