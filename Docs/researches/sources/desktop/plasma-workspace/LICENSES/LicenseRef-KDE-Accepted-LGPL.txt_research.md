# Research: sources/desktop/plasma-workspace/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt

Source group: `group-012407-5acfc3ae0906`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/LICENSES/BSD-2-Clause.txt`
- **Purpose:** Canonical BSD 2-Clause license text (permissive, minimal conditions).
- **Important symbols/config:** Placeholder fields `<year>` and `<owner>` must be replaced in real notices; key obligations are retention of copyright + disclaimer.
- **Dependencies:** No code/runtime deps; legal dependency is preserving this notice in source/binary redistributions.
- **Integration role:** Shared license template for files marked BSD-2-Clause in the repo’s licensing metadata.
- **Risks:** Missing notice propagation in binary docs is a common compliance failure.
- **Study notes:** Compare with BSD-3-Clause to understand the added non-endorsement clause there.

### `sources/desktop/plasma-workspace/LICENSES/BSD-3-Clause.txt`
- **Purpose:** BSD 3-Clause template (permissive, adds non-endorsement restriction).
- **Important symbols/config:** Same placeholders `<year>`, `<owner>`; clause 3 forbids using contributor/copyright-holder names for endorsement.
- **Dependencies:** Legal-text inclusion requirements for source/binary distribution.
- **Integration role:** Reference text for components declared as BSD-3-Clause.
- **Risks:** Marketing/README language can accidentally violate the endorsement clause.
- **Study notes:** Delta vs BSD-2 is mostly clause 3; obligations otherwise similar.

### `sources/desktop/plasma-workspace/LICENSES/CC0-1.0.txt`
- **Purpose:** Public-domain-style dedication via waiver + fallback permissive license.
- **Important symbols/config:** Core sections are **Waiver**, **Public License Fallback**, and **Limitations** (notably no patent/trademark grant).
- **Dependencies:** Jurisdiction-dependent validity; fallback license handles partial invalidity.
- **Integration role:** Used for assets/data intended for maximal reuse with near-zero restrictions.
- **Risks:** Teams may wrongly assume patent/trademark rights are granted; they are explicitly not.
- **Study notes:** CC0 is stronger on rights surrender than MIT/BSD but different in patent posture.

### `sources/desktop/plasma-workspace/LICENSES/GPL-2.0-only.txt`
- **Purpose:** Strong copyleft license fixed to GPL version 2 only.
- **Important symbols/config:** “only” means no automatic upgrade to GPLv3; source-offer obligations in section 3.
- **Dependencies:** Redistribution workflows must provide corresponding source and preserve license notices.
- **Integration role:** Governs GPLv2-only files/components where downstream must remain GPLv2-compatible.
- **Risks:** License incompatibility with GPLv3-only code and some other modern terms.
- **Study notes:** Key operational sections for packagers: 2 (modified works), 3 (object code/source offer), 6 (no extra restrictions).

### `sources/desktop/plasma-workspace/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** GPLv2 baseline with upgrade option to later FSF GPL versions.
- **Important symbols/config:** “or-later” materially changes compatibility by permitting GPLv3 adoption downstream.
- **Dependencies:** Same copyleft/source duties as GPLv2 when chosen version is v2.
- **Integration role:** Flexibility bridge for mixed GPL ecosystems over time.
- **Risks:** Inconsistent version selection across packages can still cause confusion in combined distributions.
- **Study notes:** Treat as a compatibility lever compared to `-only`.

### `sources/desktop/plasma-workspace/LICENSES/GPL-3.0-only.txt`
- **Purpose:** Strong copyleft fixed to GPLv3.
- **Important symbols/config:** Adds anti-Tivoization/install-info concepts, explicit patent terms, anti-circumvention language.
- **Dependencies:** If conveying User Products, installation information duties may apply.
- **Integration role:** Legal basis for GPLv3-only code in Plasma workspace.
- **Risks:** Distribution in locked-down hardware/software stacks can trigger noncompliance.
- **Study notes:** Focus on sections 6 (conveying non-source), 10–11 (downstream/patents), 15–17 (warranty/liability).

### `sources/desktop/plasma-workspace/LICENSES/LGPL-2.0-only.txt`
- **Purpose:** Historic GNU Library GPL v2 text (pre-LGPL 2.1 naming).
- **Important symbols/config:** Permits proprietary linking under conditions (relinkability/object files), but modifications to library remain copylefted.
- **Dependencies:** Compliance depends on how linking/distribution is performed.
- **Integration role:** Legacy license text for older library-licensed code.
- **Risks:** Often confused with LGPL-2.1; obligations differ subtly.
- **Study notes:** Section 6 is operationally critical for executables using the library.

### `sources/desktop/plasma-workspace/LICENSES/LGPL-2.0-or-later.txt`
- **Purpose:** Same LGPL-2.0 terms plus upgrade option.
- **Important symbols/config:** “or-later” allows adopting LGPL 2.1/3.0 terms downstream.
- **Dependencies:** Linking/distribution mechanism determines required source/object deliverables.
- **Integration role:** Compatibility buffer for legacy library code.
- **Risks:** Tooling may misidentify as LGPL-2.1 unless metadata is explicit.
- **Study notes:** Keep SPDX precision to avoid accidental relicensing assumptions.

### `sources/desktop/plasma-workspace/LICENSES/LGPL-2.1-only.txt`
- **Purpose:** GNU Lesser GPL v2.1 fixed version; standard weak-copyleft library license.
- **Important symbols/config:** Adds clearer shared-library mechanism path (sec. 6b) for compliance.
- **Dependencies:** Requires ability for user relinking/modification path in distributed binaries.
- **Integration role:** Common license for libraries intended for broad adoption, including proprietary applications.
- **Risks:** Static-link distribution without proper object/source materials is a frequent violation.
- **Study notes:** Distinguish “work based on library” vs “work that uses library”.

### `sources/desktop/plasma-workspace/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** LGPL-2.1 with upgrade flexibility.
- **Important symbols/config:** “or-later” allows migration to LGPLv3 terms where useful.
- **Dependencies:** Same weak-copyleft mechanics as 2.1 unless later version selected.
- **Integration role:** Long-term compatibility for libraries in mixed-license dependency trees.
- **Risks:** Ambiguity in downstream chosen version can complicate legal review.
- **Study notes:** Ensure build/distribution scripts can satisfy either static or dynamic linking obligations.

### `sources/desktop/plasma-workspace/LICENSES/LGPL-3.0-only.txt`
- **Purpose:** LGPLv3 fixed version; weak copyleft built on GPLv3 plus additional permissions.
- **Important symbols/config:** Defines **Application**, **Combined Work**, **Minimal Corresponding Source**, **Corresponding Application Code**.
- **Dependencies:** Inherits GPLv3 framework; compliance hinges on combined-work conveyance options (4d0/4d1) and possible installation info.
- **Integration role:** Modern library licensing with explicit combined-work model.
- **Risks:** Missing combined-work notices/source paths in binary releases.
- **Study notes:** Treat as “GPLv3 core + LGPL permissions layer.”

### `sources/desktop/plasma-workspace/LICENSES/LGPL-3.0-or-later.txt`
- **Purpose:** LGPLv3 with future-version upgrade option.
- **Important symbols/config:** Same combined-work machinery as LGPLv3; adds version-forward compatibility.
- **Dependencies:** Relies on GPLv3 text and mechanisms referenced by LGPLv3.
- **Integration role:** Future-proof weak copyleft marker for library code.
- **Risks:** Version-choice ambiguity in audits if SPDX tags are inconsistent.
- **Study notes:** Keep explicit SPDX expressions in file headers to pin intent.

### `sources/desktop/plasma-workspace/LICENSES/LicenseRef-KDE-Accepted-GPL.txt`
- **Purpose:** KDE-specific proxy clause for GPL: “GPLv3 or later version accepted by KDE e.V. membership.”
- **Important symbols/config:** Custom `LicenseRef-*`; proxy mechanism references GPLv3 section 14.
- **Dependencies:** Depends on GPLv3 base license semantics plus KDE e.V. governance decisions.
- **Integration role:** Project-level policy hook for controlled future GPL version adoption.
- **Risks:** Non-standard license ID may be unsupported by simplistic tooling unless `LicenseRef` handling is configured.
- **Study notes:** This is not standalone; interpret together with GPLv3 text.

### `sources/desktop/plasma-workspace/LICENSES/LicenseRef-KDE-Accepted-LGPL.txt`
- **Purpose:** KDE-specific proxy clause for LGPL: “LGPLv3 or later version accepted by KDE e.V. membership.”
- **Important symbols/config:** Custom `LicenseRef-*`; proxy mapped to LGPLv3 section 6.
- **Dependencies:** Depends on LGPLv3/GPLv3 legal framework and KDE e.V. proxy decisions.
- **Integration role:** Same governance-controlled versioning model for LGPL-licensed library code.
- **Risks:** Toolchain/compliance scanners may need explicit mapping for this custom reference.
- **Study notes:** Warranty sentence references GPL details; verify surrounding files provide full LGPL/GPL texts.

### `sources/desktop/plasma-workspace/LICENSES/MIT.txt`
- **Purpose:** Standard MIT permissive license template.
- **Important symbols/config:** Placeholders `<year>` and `<copyright holders>`; mandatory notice inclusion.
- **Dependencies:** No reciprocal source-sharing duties; only attribution + disclaimer retention.
- **Integration role:** Used for highly permissive components/snippets/assets.
- **Risks:** Forgetting to carry notice into redistributed bundles/minified artifacts.
- **Study notes:** Compare with BSD-2: functionally similar permissiveness with different wording conventions.

