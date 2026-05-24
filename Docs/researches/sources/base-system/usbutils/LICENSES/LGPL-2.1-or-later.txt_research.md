# Research: sources/base-system/usbutils/LICENSES/LGPL-2.1-or-later.txt

Source group: `group-009211-f0da7b794b18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/usbutils/LICENSES/CC0-1.0.txt`
- **Purpose:** Canonical CC0-1.0 license text plus SPDX metadata for files intended to be dedicated to the public domain-equivalent waiver.
- **Important symbols/configuration:** `Valid-License-Identifier: CC0-1.0`, `SPDX-URL`, and usage tag `SPDX-License-Identifier: CC0-1.0`.
- **Dependencies:** Relies on SPDX tooling/conventions and project license-scanning workflows; no runtime/code dependency.
- **Integration role:** Acts as a reference payload for compliance checks and for mapping SPDX headers in usbutils sources.
- **Risks:** CC0 waiver scope can vary by jurisdiction; patent/trademark rights are explicitly not waived; misuse on code with third-party rights can create legal ambiguity.
- **Study notes:** Key structure is waiver-first with fallback license if waiver is invalid; strong “as-is” disclaimer language.

## `sources/base-system/usbutils/LICENSES/GPL-2.0-only.txt`
- **Purpose:** Full GPLv2 legal text with SPDX alias support, primarily for “v2 only” tagging in source files.
- **Important symbols/configuration:** Valid IDs include `GPL-2.0`, `GPL-2.0-only`, `GPL-2.0+`, `GPL-2.0-or-later`; usage guide distinguishes only vs later.
- **Dependencies:** SPDX identifier parsing and distribution processes that provide corresponding source.
- **Integration role:** Compliance anchor for copylefted usbutils components where GPLv2 terms govern redistribution/modification.
- **Risks:** Mislabeling `-only` vs `-or-later` changes downstream relicensing rights; noncompliant binary distribution (missing source offer) is a common failure mode.
- **Study notes:** Core obligations: preserve notices, provide source for binaries, no additional recipient restrictions, automatic termination on breach.

## `sources/base-system/usbutils/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** GPLv2 text file used when code is licensed as GPL-2.0-or-later.
- **Important symbols/configuration:** Same valid SPDX identifiers listed as the `GPL-2.0-only` file; usage guide calls out `GPL-2.0+` / `GPL-2.0-or-later`.
- **Dependencies:** Same SPDX/compliance pipeline dependencies as other license texts.
- **Integration role:** Provides legal reference for files granting “v2 or any later FSF GPL version” upgrade path.
- **Risks:** Text body is identical to GPLv2; effective intent depends on SPDX tag choice in each source file, so header accuracy is critical.
- **Study notes:** Treat this as metadata-distinguished from `GPL-2.0-only`; downstream can opt into later GPL versions only when explicitly tagged.

## `sources/base-system/usbutils/LICENSES/GPL-3.0-only.txt`
- **Purpose:** Full GPLv3 legal text and SPDX guidance for GPL-3.0-only / -or-later licensing.
- **Important symbols/configuration:** `Valid-License-Identifier` includes `GPL-3.0-only`, `GPL-3.0+`, `GPL-3.0-or-later`; usage examples for each.
- **Dependencies:** SPDX compliance tooling; distribution workflows must handle GPLv3 “Corresponding Source” and installation-information requirements where applicable.
- **Integration role:** Reference for stronger modern copyleft obligations (anti-tivoization, explicit patent terms) in relevant usbutils files.
- **Risks:** Mixing GPLv2-only and GPLv3-only code can cause compatibility issues; missed GPLv3-specific obligations (e.g., user product install info) is compliance risk.
- **Study notes:** Distinguishing features vs GPLv2: explicit patent clauses, anti-circumvention language, additional terms framework, cure/reinstatement mechanics.

## `sources/base-system/usbutils/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** LGPL-2.1 text for library components intended to permit broader linking than GPL while preserving library freedoms.
- **Important symbols/configuration:** IDs include `LGPL-2.1`, `LGPL-2.1-only`, `LGPL-2.1+`, `LGPL-2.1-or-later`; usage guide emphasizes `LGPL-2.1+`.
- **Dependencies:** SPDX identifiers and build/distribution practices that can provide relinkable objects/source when required.
- **Integration role:** Legal basis for components meant to be linkable by non-(L)GPL applications under LGPL conditions.
- **Risks:** Static-linking and object-file/relink obligations are easy to violate; incorrect assumption that LGPL has no copyleft obligations is a common error.
- **Study notes:** Key concept split: “work based on the library” vs “work that uses the library,” with Section 6 defining executable distribution conditions.

## `sources/base-system/usbutils/LICENSES/MIT.txt`
- **Purpose:** Standard MIT permissive license template with SPDX metadata.
- **Important symbols/configuration:** `Valid-License-Identifier: MIT`; required source header `SPDX-License-Identifier: MIT`.
- **Dependencies:** SPDX/license scanners; no copyleft distribution machinery required.
- **Integration role:** Enables permissive licensing for eligible usbutils files while retaining attribution and warranty disclaimer.
- **Risks:** Must retain copyright + permission notice in substantial copies; mixing with copyleft code can still elevate effective obligations at distribution level.
- **Study notes:** Minimal obligations compared to GPL/LGPL; broad grant includes use, modification, sublicense, and sale with “as-is” warranty disclaimer.

