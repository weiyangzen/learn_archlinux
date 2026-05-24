# Research: sources/desktop/qtbase/LICENSES/LicenseRef-BSD-3-Clause-with-PCRE2-Binary-Like-Packages-Exception.txt

Source group: `group-013337-c8000da6859d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/LICENSES/AFL-2.1.txt`
- **Purpose:** Full text of Academic Free License 2.1 for third-party components.
- **Important symbols/configuration:** Sections on copyright grant, patent grant, source-availability obligation, attribution notice, patent-action termination, venue/jurisdiction.
- **Dependencies:** Legal dependency on correct per-file license notices and attribution text in covered sources.
- **Integration role:** Canonical license payload used by QtBase compliance metadata/packaging.
- **Risks / study notes:** AFL-2.1 has uncommon terms (source-repo obligation, explicit assent language, patent termination); verify compatibility in mixed-license distributions.

### `sources/desktop/qtbase/LICENSES/Apache-2.0.txt`
- **Purpose:** Apache License 2.0 reference text.
- **Important symbols/configuration:** `NOTICE` handling, patent grant + patent retaliation, contribution definition, redistribution conditions.
- **Dependencies:** Works with per-component NOTICE files and preserved headers.
- **Integration role:** Standard permissive license commonly attached to bundled deps.
- **Risks / study notes:** Missed NOTICE propagation is a common compliance failure; ensure patent-termination implications are understood.

### `sources/desktop/qtbase/LICENSES/BSD-2-Clause.txt`
- **Purpose:** BSD-2-Clause template text.
- **Important symbols/configuration:** Two redistribution conditions (source notice retention + binary notice reproduction).
- **Dependencies:** Requires copyright owner/year substitution in actual component headers.
- **Integration role:** Baseline permissive license option in QtBase third-party set.
- **Risks / study notes:** Template placeholders indicate this file is a generic text, not ownership evidence by itself.

### `sources/desktop/qtbase/LICENSES/BSD-3-Clause.txt`
- **Purpose:** BSD-3-Clause template text.
- **Important symbols/configuration:** Adds non-endorsement clause to BSD-2 conditions.
- **Dependencies:** Needs matching per-source copyright notices.
- **Integration role:** Used for components under standard 3-clause BSD terms.
- **Risks / study notes:** Ensure marketing/use of contributor names does not violate endorsement prohibition.

### `sources/desktop/qtbase/LICENSES/BSD-4-Clause.txt`
- **Purpose:** BSD-4-Clause (original advertising clause) template.
- **Important symbols/configuration:** Advertising acknowledgment clause + non-endorsement clause.
- **Dependencies:** Requires distribution docs/ads to include mandated acknowledgement.
- **Integration role:** Preserves legacy license text for older bundled material.
- **Risks / study notes:** Advertising clause is burdensome and often incompatible with modern policy baselines.

### `sources/desktop/qtbase/LICENSES/BSL-1.0.txt`
- **Purpose:** Boost Software License 1.0 text.
- **Important symbols/configuration:** Broad grant; notice retention except pure object-code-only derivatives.
- **Dependencies:** Notice inclusion in source and derivative copies.
- **Integration role:** Permissive license file for Boost-like dependencies.
- **Risks / study notes:** Straightforward; low-friction permissive terms, but keep full notice intact.

### `sources/desktop/qtbase/LICENSES/Bitstream-Vera.txt`
- **Purpose:** Composite font license text (Bitstream Vera / Arev / TeX Gyre DJV Math / AMS fonts notes).
- **Important symbols/configuration:** Rename requirement for modified fonts; no standalone font-typeface sale; trademark/name-use restrictions.
- **Dependencies:** Applies to specific font assets and their naming/distribution behavior.
- **Integration role:** Governs font resources potentially shipped with Qt-related tooling/docs.
- **Risks / study notes:** Font renaming obligations are easy to miss; mixed provenance in one file requires careful asset-level tracking.

### `sources/desktop/qtbase/LICENSES/CC0-1.0.txt`
- **Purpose:** CC0 1.0 public-domain dedication + fallback license.
- **Important symbols/configuration:** Waiver section, fallback non-exclusive license, explicit patent/trademark carve-outs.
- **Dependencies:** Depends on jurisdictional validity of waiver/fallback.
- **Integration role:** Used for data/content contributed under near-public-domain terms.
- **Risks / study notes:** Not a patent grant; moral-rights and local-law limits can survive in some jurisdictions.

### `sources/desktop/qtbase/LICENSES/FTL.txt`
- **Purpose:** FreeType License text.
- **Important symbols/configuration:** Credit requirement, source/binary redistribution conditions, no-warranty, name-use limits.
- **Dependencies:** Relevant to FreeType-derived code/assets and associated docs.
- **Integration role:** Supports font-rendering stack compliance where FreeType code is bundled.
- **Risks / study notes:** Mandatory acknowledgment language should be reflected in product/legal docs.

### `sources/desktop/qtbase/LICENSES/GFDL-1.3-no-invariants-only.txt`
- **Purpose:** GNU Free Documentation License 1.3 variant (no invariant sections / no cover texts).
- **Important symbols/configuration:** Transparent/Opaque copy requirements, modification/combination rules, copyleft for documentation.
- **Dependencies:** Applies to documentation artifacts, not typical code modules.
- **Integration role:** Legal basis for shipping/modifying certain manuals or text resources.
- **Risks / study notes:** Operationally heavy obligations for large-scale doc redistribution; verify doc pipeline handles required notices/history.

### `sources/desktop/qtbase/LICENSES/GPL-2.0-only.txt`
- **Purpose:** GNU GPL v2 (only) full text.
- **Important symbols/configuration:** Strong copyleft, source-offer rules (Sec. 3), no additional restrictions (Sec. 6).
- **Dependencies:** Requires complete corresponding source workflows for binary distribution.
- **Integration role:** Reference license for GPLv2-only components in tree.
- **Risks / study notes:** “Only” is strict; cannot auto-upgrade to GPLv3 terms.

### `sources/desktop/qtbase/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** GPLv2 text used with “or later” licensing expression.
- **Important symbols/configuration:** Same GPLv2 body; version-upgrade option comes from component notices/SPDX usage.
- **Dependencies:** Must track whether each file actually grants “or later.”
- **Integration role:** Allows dual interpretation path in compliance tooling.
- **Risks / study notes:** Confusing this with `-only` can create licensing errors in redistribution decisions.

### `sources/desktop/qtbase/LICENSES/GPL-3.0-only.txt`
- **Purpose:** GNU GPL v3 (only) full text.
- **Important symbols/configuration:** Anti-tivoization/installation info, explicit patent provisions, anti-circumvention language.
- **Dependencies:** Distribution processes must satisfy Corresponding Source + installation-info requirements where applicable.
- **Integration role:** License reference for GPLv3-only covered parts.
- **Risks / study notes:** Stronger patent/device obligations than GPLv2; mixing with incompatible terms must be reviewed.

### `sources/desktop/qtbase/LICENSES/HPND.txt`
- **Purpose:** Historical Permission Notice and Disclaimer template.
- **Important symbols/configuration:** Permissive grant with documentation notice + non-advertising clause.
- **Dependencies:** Uses placeholders for holder/year/entities.
- **Integration role:** Legacy permissive license text for older upstream snippets.
- **Risks / study notes:** Variants of HPND exist; confirm exact text-to-SPDX mapping per component.

### `sources/desktop/qtbase/LICENSES/IJG.txt`
- **Purpose:** Independent JPEG Group license text.
- **Important symbols/configuration:** README inclusion for source redistrib, required attribution in executable docs, no name-use in publicity.
- **Dependencies:** Applies to IJG-derived JPEG code paths.
- **Integration role:** Governs JPEG-related bundled code/legal notices.
- **Risks / study notes:** Source distribution requires unaltered notice + change documentation; ensure docs include required statement.

### `sources/desktop/qtbase/LICENSES/IPL-1.0.txt`
- **Purpose:** IBM Public License 1.0 text.
- **Important symbols/configuration:** Contributor-based patent/copyright grants, commercial contributor indemnity, NY governing law.
- **Dependencies:** Needs source availability and contributor-origin labeling.
- **Integration role:** Legacy weak-copyleft/public license reference for specific deps.
- **Risks / study notes:** Less commonly used today; compatibility and policy acceptance should be explicitly checked.

### `sources/desktop/qtbase/LICENSES/Imlib2.txt`
- **Purpose:** Imlib2-specific permissive license variant.
- **Important symbols/configuration:** Requires source availability or documented public acknowledgment if source not public.
- **Dependencies:** Mentions `COPYING-PLAIN` explanatory doc.
- **Integration role:** Governs specific third-party code copied from Imlib2 ecosystem.
- **Risks / study notes:** Extra acknowledgment/source-offer language differs from plain MIT; easy to misclassify.

### `sources/desktop/qtbase/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** GNU LGPL v2.1 (or later) full text.
- **Important symbols/configuration:** Library/application distinction, relinking requirements, shared-library compliance options.
- **Dependencies:** Build/distribution must preserve relinkability or provide objects/source paths.
- **Integration role:** Core license path for many Qt libraries and third-party libs.
- **Risks / study notes:** Static linking compliance is the primary operational risk.

### `sources/desktop/qtbase/LICENSES/LGPL-3.0-only.txt`
- **Purpose:** GNU LGPL v3 text (with GPLv3 incorporation by reference).
- **Important symbols/configuration:** Combined Work rules, Minimal Corresponding Source, installation information conditionality.
- **Dependencies:** Tied to GPLv3 definitions and conveyance rules.
- **Integration role:** License text for LGPLv3-governed libraries/components.
- **Risks / study notes:** Device/install-info obligations can trigger depending on distribution model.

### `sources/desktop/qtbase/LICENSES/Libpng.txt`
- **Purpose:** Legacy libpng license notice set (v1 style and history).
- **Important symbols/configuration:** Misrepresentation prohibition, altered-source marking, notice retention.
- **Dependencies:** Mentions `png.h` as authoritative on discrepancies.
- **Integration role:** Historical/legal compatibility text for libpng-based code.
- **Risks / study notes:** Coexists with newer `libpng-2.0.txt`; avoid conflicting attribution blocks.

### `sources/desktop/qtbase/LICENSES/LicenseRef-BSD-3-Clause-with-PCRE2-Binary-Like-Packages-Exception.txt`
- **Purpose:** BSD-3-Clause text plus PCRE2 binary-like package exception.
- **Important symbols/configuration:** Binary-redistribution condition scoped to direct packager, not full downstream chain.
- **Dependencies:** Applies specifically where PCRE2 exception is asserted.
- **Integration role:** Custom license ref for precise compliance semantics in Qt’s metadata.
- **Risks / study notes:** Nonstandard `LicenseRef` requires tooling support beyond plain SPDX IDs.

### `sources/desktop/qtbase/LICENSES/LicenseRef-ICC-License.txt`
- **Purpose:** ICC sRGB profile license text.
- **Important symbols/configuration:** Unrestricted use/embedding/sale; altered profiles must remove original identification and avoid misrepresentation.
- **Dependencies:** Asset-specific to `sRGB2014.icc`.
- **Integration role:** Governs embedded color profile redistribution.
- **Risks / study notes:** Preserve provenance and renaming rules for modified ICC assets.

### `sources/desktop/qtbase/LICENSES/LicenseRef-Lcs-Telegraphics.txt`
- **Purpose:** Very short permissive notice for included text/information.
- **Important symbols/configuration:** Free use/copy/distribution without compensation/restrictions.
- **Dependencies:** None beyond attribution context from source origin.
- **Integration role:** Captures minimal-license third-party text inclusion.
- **Risks / study notes:** Sparse wording; maintain traceability to originating files.

### `sources/desktop/qtbase/LICENSES/LicenseRef-Qt-Commercial.txt`
- **Purpose:** Qt commercial licensing reference notice.
- **Important symbols/configuration:** Rights defined by written agreement or accepted purchase/download terms.
- **Dependencies:** External contract terms at Qt legal URLs.
- **Integration role:** Signals alternative proprietary licensing path alongside open-source terms.
- **Risks / study notes:** Compliance is contract-driven, not inferable from repository text alone.

### `sources/desktop/qtbase/LICENSES/LicenseRef-SHA1-Public-Domain.txt`
- **Purpose:** Public-domain declaration for a SHA-1 implementation.
- **Important symbols/configuration:** “100% free public domain” claim + author/contact URL.
- **Dependencies:** Jurisdictional recognition of public-domain dedication may vary.
- **Integration role:** Allows low-friction inclusion of hashing code.
- **Risks / study notes:** Some organizations still request fallback licensing language for public-domain code.

### `sources/desktop/qtbase/LICENSES/Linux-syscall-note.txt`
- **Purpose:** Linux syscall exception note by Linus Torvalds.
- **Important symbols/configuration:** Clarifies user programs using syscalls are not derivative works; kernel uses GPLv2 (not later) unless stated.
- **Dependencies:** Interprets Linux kernel licensing context.
- **Integration role:** Legal clarification for kernel-interface consumers.
- **Risks / study notes:** Note is interpretive context, not a standalone full license.

### `sources/desktop/qtbase/LICENSES/MIT-Khronos-old.txt`
- **Purpose:** Khronos MIT-style license variant.
- **Important symbols/configuration:** Standard MIT grant + explicit warning about modified files no longer reflecting normative standards.
- **Dependencies:** References Khronos registry as normative source.
- **Integration role:** Governs Khronos header/spec material vendored in tree.
- **Risks / study notes:** If modified locally, avoid presenting as normative Khronos standard text.

### `sources/desktop/qtbase/LICENSES/MIT-open-group.txt`
- **Purpose:** Open Group MIT-like permissive notice.
- **Important symbols/configuration:** Permission grant with notice retention; includes duplicate inclusion sentence.
- **Dependencies:** Placeholder year fields and owner naming.
- **Integration role:** License template for Open Group sourced fragments.
- **Risks / study notes:** Text has slight wording irregularities; rely on associated source headers for definitive attribution.

### `sources/desktop/qtbase/LICENSES/MIT.txt`
- **Purpose:** Canonical MIT license template.
- **Important symbols/configuration:** Broad grant + notice retention + warranty disclaimer.
- **Dependencies:** Requires filled copyright holder/year in actual code files.
- **Integration role:** Standard permissive baseline for many dependencies.
- **Risks / study notes:** Easy compliance, but attribution stripping remains a common packaging issue.

### `sources/desktop/qtbase/LICENSES/MPL-2.0.txt`
- **Purpose:** Mozilla Public License 2.0 text.
- **Important symbols/configuration:** File-level copyleft, executable/source distribution duties, secondary-license compatibility mechanism, patent retaliation.
- **Dependencies:** Requires preserving notices and source availability for covered files.
- **Integration role:** Enables mixed proprietary/open larger works while protecting modified MPL files.
- **Risks / study notes:** Track “Incompatible With Secondary Licenses” marker carefully.

### `sources/desktop/qtbase/LICENSES/Qt-GPL-exception-1.0.txt`
- **Purpose:** Qt-specific GPL exception text.
- **Important symbols/configuration:** Exception for generated output and plugin combination with source-offer condition for base application.
- **Dependencies:** Operates only in conjunction with underlying GPL-licensed application.
- **Integration role:** Narrows GPL friction for specific Qt tooling/plugin scenarios.
- **Risks / study notes:** Must verify exception applicability scope per component; not a standalone license.

### `sources/desktop/qtbase/LICENSES/SPL-1.0.txt`
- **Purpose:** Sun Public License 1.0 (historical weak copyleft).
- **Important symbols/configuration:** Source availability, modification disclosure, legal file requirements, patent-litigation termination, California venue.
- **Dependencies:** Strong notice/process obligations for modified/executable distribution.
- **Integration role:** Legacy license reference for old Sun-derived code.
- **Risks / study notes:** Rare in modern stacks; policy and compatibility review is usually required.

### `sources/desktop/qtbase/LICENSES/Unicode-3.0.txt`
- **Purpose:** Unicode License v3 for Unicode data/software.
- **Important symbols/configuration:** Broad grant over data files/software; notice retention in files/docs; no-advertising-with-name clause.
- **Dependencies:** Applies to Unicode data assets and related software payloads.
- **Integration role:** Legal basis for Unicode tables/data embedded in Qt text processing.
- **Risks / study notes:** Ensure data-file redistributions keep required notice placement.

### `sources/desktop/qtbase/LICENSES/X11.txt`
- **Purpose:** X11 permissive license text.
- **Important symbols/configuration:** MIT-like grant with explicit X Consortium name-use restriction.
- **Dependencies:** Attribution in copies/substantial portions.
- **Integration role:** Common for X Window System-derived code snippets.
- **Risks / study notes:** Keep trademark/name-use restrictions visible in legal notices.

### `sources/desktop/qtbase/LICENSES/Xerox.txt`
- **Purpose:** Xerox permissive license with export-control clause.
- **Important symbols/configuration:** Must include copyright/paragraphs; U.S. export-law compliance requirement.
- **Dependencies:** Export-control compliance for distributions.
- **Integration role:** Governs specific Xerox-origin legacy code.
- **Risks / study notes:** Export-law clause is nontrivial operationally vs standard permissive licenses.

### `sources/desktop/qtbase/LICENSES/Zlib.txt`
- **Purpose:** zlib license text.
- **Important symbols/configuration:** No misrepresentation, mark altered versions, preserve notice.
- **Dependencies:** Minimal; applies to zlib-derived code.
- **Integration role:** Very permissive license used widely in compression-related components.
- **Risks / study notes:** Frequently confused with public domain; still requires notice retention.

### `sources/desktop/qtbase/LICENSES/blessing.txt`
- **Purpose:** SQLite-style “blessing” notice replacing formal license text.
- **Important symbols/configuration:** Copyright disclaimer + three non-legal blessing lines.
- **Dependencies:** Often paired with public-domain assertions in upstream context.
- **Integration role:** Captures provenance for files carrying this unconventional notice.
- **Risks / study notes:** Legal enforceability/interpretation can be ambiguous for strict compliance programs.

### `sources/desktop/qtbase/LICENSES/libpng-2.0.txt`
- **Purpose:** Current PNG Reference Library License v2 plus historical v1 text.
- **Important symbols/configuration:** Modern copyright block (through 2024), standard 3 restrictions, historical compatibility section.
- **Dependencies:** Applies to libpng code and potentially version-specific attribution expectations.
- **Integration role:** Preferred up-to-date libpng licensing reference in tree.
- **Risks / study notes:** Dual inclusion of v2 and historical v1 can confuse scanners; map component version to correct section.

