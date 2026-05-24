# Research: sources/desktop/systemsettings/LICENSES/LicenseRef-KDE-Accepted-GPL.txt

Source group: `group-017544-a1230093f1f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/systemsettings/LICENSES/BSD-2-Clause.txt`
- **Purpose:** Canonical 2-clause BSD permissive license text template.
- **Important symbols/configuration:** Placeholder fields `<year>` and `<owner>`; two redistribution conditions; broad warranty/liability disclaimer.
- **Dependencies:** No code/runtime deps; legal dependency on preserving notice/disclaimer in source and binary redistributions.
- **Integration role:** Likely a reference/license payload used by compliance metadata, packaging, or source attribution workflows.
- **Risks:** Forgetting to replace placeholders when applying to real files; missing notice reproduction in binary docs can create compliance gaps.
- **Study notes:** This is a minimal permissive license compared with GPL/LGPL copyleft files in the same directory.

### `sources/desktop/systemsettings/LICENSES/CC0-1.0.txt`
- **Purpose:** Full CC0 1.0 public-domain dedication text.
- **Important symbols/configuration:** Core constructs are **Waiver**, **Public License Fallback**, and explicit **Limitations/Disclaimers** (no patent/trademark grant).
- **Dependencies:** Depends on jurisdictional enforceability; fallback license section handles invalid waiver cases.
- **Integration role:** Provides a reusable legal text for assets/data intended for maximal reuse with near-zero restrictions.
- **Risks:** Users may incorrectly assume trademark/patent rights are included; moral-rights/publicity nuances vary by jurisdiction.
- **Study notes:** Strongest “open” grant in this folder, but still carries explicit legal caveats.

### `sources/desktop/systemsettings/LICENSES/GPL-2.0-only.txt`
- **Purpose:** GNU GPL v2 text for strict “version 2 only” copyleft.
- **Important symbols/configuration:** Sections on source distribution obligations (esp. §3), no additional restrictions (§6), termination on violation (§4).
- **Dependencies:** Compliance requires complete corresponding source availability and preservation of GPL notices.
- **Integration role:** License reference body for components pinned to GPL-2.0-only terms.
- **Risks:** Mislabeling as “or-later” changes legal upgrade rights; distribution without matching source offer is high-risk noncompliance.
- **Study notes:** Filename carries the key semantic constraint (“only”), not the body text alone.

### `sources/desktop/systemsettings/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** GNU GPL v2 text intended for “v2 or any later version” licensing.
- **Important symbols/configuration:** Same GPLv2 body, but policy meaning comes from `-or-later` designation (version-upgrade option).
- **Dependencies:** Same copyleft/source-disclosure obligations as GPL-2.0; plus governance dependency on later FSF GPL versions being selectable.
- **Integration role:** Used where maintainers allow downstream to choose future GPL versions.
- **Risks:** Confusing with `-only` can over- or under-constrain downstream licensing compatibility.
- **Study notes:** Treat filename/SPDX identity as authoritative when auditing, not just text similarity.

### `sources/desktop/systemsettings/LICENSES/GPL-3.0-only.txt`
- **Purpose:** GNU GPL v3 strict “version 3 only” copyleft license text.
- **Important symbols/configuration:** Adds anti-tivoization/installation info for User Products (§6), explicit patent clauses (§11), anti-DRM circumvention protection (§3), AGPL linking clause (§13).
- **Dependencies:** Requires corresponding source and, in some cases, installation information; depends on downstream compliance chain.
- **Integration role:** Reference for components requiring modern GPLv3 protections and patent handling.
- **Risks:** Incompatibility with some GPLv2-only code; distribution of embedded/user products without required install info can violate terms.
- **Study notes:** Substantially broader compliance surface than GPLv2.

### `sources/desktop/systemsettings/LICENSES/LGPL-2.0-only.txt`
- **Purpose:** Legacy GNU Library GPL v2 (“LGPL” predecessor wording) for libraries.
- **Important symbols/configuration:** Distinguishes “work based on library” vs “work that uses library”; allows proprietary linking under conditions (§6) while keeping library modifications copyleft.
- **Dependencies:** Requires relinkability/object availability paths for distributed executables using the library.
- **Integration role:** Legal template for older library components with weaker copyleft than GPL.
- **Risks:** Old terminology can be confused with LGPL-2.1; static-link redistribution obligations are easy to miss.
- **Study notes:** Historical license; auditing should confirm exact SPDX mapping due to naming ambiguity.

### `sources/desktop/systemsettings/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** GNU LGPL v2.1 with “or later” upgrade option.
- **Important symbols/configuration:** Explicit shared-library compliance path (§6b), relinking rights, conversion option to GPL for a copy (§3).
- **Dependencies:** Requires preserving user ability to replace/modify the LGPL library in distributed combined works.
- **Integration role:** Common legal basis for libraries intended to be linkable by both free and proprietary software.
- **Risks:** Noncompliant static linking or failing to provide relink materials/object files; confusion between `-only` and `-or-later`.
- **Study notes:** Key practical distinction from GPL: proprietary apps can link if LGPL conditions are met.

### `sources/desktop/systemsettings/LICENSES/LicenseRef-KDE-Accepted-GPL.txt`
- **Purpose:** KDE-specific GPL notice fragment defining a custom “accepted later versions” proxy rule.
- **Important symbols/configuration:** Proxy clause delegates “later version” acceptance to KDE e.V. membership (Section 14 GPLv3 proxy concept).
- **Dependencies:** Depends on external governance decisions by KDE e.V. (or approved successor).
- **Integration role:** Custom `LicenseRef-*` text to express project policy not captured by plain SPDX GPL identifiers.
- **Risks:** Tooling may not fully understand custom LicenseRef semantics; legal interpretation depends on KDE governance records.
- **Study notes:** Not a full standalone license text; functions as an additional notice layered on GPL terms.

