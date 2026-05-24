# Research: sources/base-system/cryptsetup/docs/licenses/COPYING.LGPL-2.1-or-later-WITH-cryptsetup-OpenSSL-exception

Source group: `group-001245-ad9aec6bfe73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/docs/licenses/COPYING.Apache-2.0`
- **Purpose:** Canonical Apache License 2.0 text for components/docs in `cryptsetup` that are Apache-licensed.
- **Important symbols/configuration:** Key legal terms (`License`, `Work`, `Derivative Works`, `Contribution`, `Contributor`), copyright grant (Sec. 2), patent grant + patent-termination trigger (Sec. 3), redistribution conditions including `NOTICE` handling (Sec. 4), trademark exclusion (Sec. 6), warranty/liability disclaimer (Secs. 7–8).
- **Dependencies:** Depends on correct preservation of license text and any upstream `NOTICE` file references when redistributing.
- **Integration role:** Acts as compliance anchor in `docs/licenses`; downstream packagers can satisfy “include license text” obligations from this file.
- **Risks:** Missing modified-file notices, dropped attribution/`NOTICE`, or patent-litigation scenarios can create compliance/legal exposure.
- **Study notes:** Apache-2.0 is permissive but not “no-conditions”; `NOTICE` and patent clauses are the practical review hotspots.

## FILE: `sources/base-system/cryptsetup/docs/licenses/COPYING.CC-BY-SA-4.0`
- **Purpose:** Full CC BY-SA 4.0 license text, likely for documentation/content assets rather than program code.
- **Important symbols/configuration:** Definitions around `Adapted Material`, `Licensed Rights`, `Share`, `BY-SA Compatible License`; attribution duties (Sec. 3a); ShareAlike reciprocity for adaptations (Sec. 3b); anti-DRM/downstream restriction rules (Sec. 2a(5), 3b(3)); termination/reinstatement window (Sec. 6b, 30 days).
- **Dependencies:** Requires attribution metadata and license-link propagation in redistributed/adapted materials.
- **Integration role:** Provides a separate copyleft-content license track inside the same repository where software licenses also exist.
- **Risks:** Mixing CC BY-SA content into artifacts without ShareAlike propagation or attribution can force unintended relicensing/noncompliance.
- **Study notes:** Distinguish “software code license” vs “content license”; BY-SA obligations trigger strongly on adaptations/shared outputs.

## FILE: `sources/base-system/cryptsetup/docs/licenses/COPYING.GPL-2.0-or-later-WITH-cryptsetup-OpenSSL-exception`
- **Purpose:** GPL v2-or-later baseline plus project-specific OpenSSL linking exception.
- **Important symbols/configuration:** GPL redistribution/source obligations (Secs. 1–3), no additional restrictions (Sec. 6), patent conflict rule (Sec. 7), “or later” version upgrade option (Sec. 9), and appended OpenSSL exception permitting linking under stated per-file conditions.
- **Dependencies:** Depends on per-source-file exception notices and consistent retention/removal behavior of the exception text when modifying/redistributing.
- **Integration role:** Enables GPL-governed code in `cryptsetup` to interoperate with OpenSSL without default GPL/OpenSSL incompatibility blocking distribution.
- **Risks:** Misapplying exception scope (assuming global when file-scoped), deleting exception text inconsistently, or failing GPL source-offer requirements for binaries.
- **Study notes:** Treat the OpenSSL clause as a narrow exception layered on GPL, not a replacement; verify exception presence in each relevant source file.

## FILE: `sources/base-system/cryptsetup/docs/licenses/COPYING.LGPL-2.1-or-later-WITH-cryptsetup-OpenSSL-exception`
- **Purpose:** LGPL v2.1-or-later text plus the same cryptsetup OpenSSL linking exception.
- **Important symbols/configuration:** LGPL library/use distinction (Secs. 5–6), relinking requirements for distributed executables, allowance for proprietary apps under LGPL conditions, “or later” upgrade clause (Sec. 13), appended OpenSSL exception management language.
- **Dependencies:** Requires fulfillment of LGPL distribution mechanics (source/object/relink path) plus correct handling of exception statements in modified files.
- **Integration role:** Governs library-style components where weaker copyleft is intended, while preserving practical OpenSSL linkage compatibility.
- **Risks:** Noncompliance often occurs in Section 6 obligations (insufficient relink materials), and in misunderstanding when exception text must be retained or removed.
- **Study notes:** For audits, check three things first: LGPL notice presence, relinkability path, and consistency of OpenSSL exception across touched files.

