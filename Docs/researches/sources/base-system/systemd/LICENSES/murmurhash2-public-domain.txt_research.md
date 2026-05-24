# Research: sources/base-system/systemd/LICENSES/murmurhash2-public-domain.txt

Source group: `group-008412-f477a3b61b76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/LICENSES/BSD-2-Clause.txt`
- **Purpose:** Canonical 2-clause BSD template used for files/components under permissive redistribution terms.
- **Important symbols/configuration:** Two required conditions (retain notice in source and binary distributions); broad warranty/liability disclaimer.
- **Dependencies:** No code/runtime deps; tied to SPDX identifier `BSD-2-Clause`.
- **Integration role:** Supports inclusion of externally sourced permissive code in systemd while preserving attribution and disclaimer requirements.
- **Risks:** Compliance failures if copyright/conditions text is omitted in redistributed binaries/docs.
- **Study notes:** This is a placeholder template (`<year> <owner>`), not a project-specific attribution record.

### FILE: `sources/base-system/systemd/LICENSES/BSD-3-Clause.txt`
- **Purpose:** 3-clause BSD license text (Chromium OS-authored variant) with non-endorsement clause.
- **Important symbols/configuration:** Adds clause prohibiting use of contributor/company names for endorsement without permission.
- **Dependencies:** No runtime deps; corresponds to SPDX `BSD-3-Clause`.
- **Integration role:** Used for specific imported files/scripts listed in licensing metadata (e.g., Chromium OS tooling).
- **Risks:** Missing third clause in downstream docs can create license non-compliance.
- **Study notes:** Functionally permissive like BSD-2, but stricter on branding/endorsement.

### FILE: `sources/base-system/systemd/LICENSES/CC0-1.0.txt`
- **Purpose:** Public-domain-like dedication with fallback license where full waiver is invalid.
- **Important symbols/configuration:** Sections on waiver, fallback public license, and explicit limitations (no patent/trademark grant).
- **Dependencies:** No code deps; SPDX `CC0-1.0`.
- **Integration role:** Applied to selected utility/hash sources in systemd to maximize reuse freedom.
- **Risks:** Jurisdictional ambiguity around moral rights/waiver scope; must still respect third-party rights not owned by affirmer.
- **Study notes:** Distinct from permissive licenses by aiming to relinquish rights, then licensing as fallback.

### FILE: `sources/base-system/systemd/LICENSES/LGPL-2.0-or-later.txt`
- **Purpose:** Copyleft library license text enabling linking under conditions while preserving user freedoms.
- **Important symbols/configuration:** Relinking/object-file obligations, derivative-vs-use distinction, “or later” version option, no-warranty sections.
- **Dependencies:** No runtime deps; SPDX-aligned conceptually to `LGPL-2.0-or-later`.
- **Integration role:** Historical/compatibility license artifact for components carrying this exact grant.
- **Risks:** Distribution risk if relinkability/source-offer obligations are not met; mixing with incompatible proprietary terms can block redistribution.
- **Study notes:** README states systemd default is mostly `LGPL-2.1-or-later`; this file still matters for specifically tagged sources.

### FILE: `sources/base-system/systemd/LICENSES/Linux-syscall-note.txt`
- **Purpose:** Linux kernel syscall exception note clarifying normal syscall use is not derivative work.
- **Important symbols/configuration:** Limits GPL interpretation for user programs; emphasizes kernel’s valid GPL version context.
- **Dependencies:** Paired with SPDX expression `GPL-2.0 WITH Linux-syscall-note`.
- **Integration role:** Enables safe inclusion/use of copied kernel UAPI headers within defined exception scope.
- **Risks:** Misapplying exception outside syscall/header context can cause incorrect license assumptions.
- **Study notes:** This is an exception note, not a standalone permissive license.

### FILE: `sources/base-system/systemd/LICENSES/MIT-0.txt`
- **Purpose:** Zero-attribution MIT variant granting broad rights without notice-retention condition.
- **Important symbols/configuration:** No attribution clause; includes standard “AS IS” warranty disclaimer.
- **Dependencies:** No runtime deps; SPDX `MIT-0`.
- **Integration role:** Used for examples/config-like files to maximize copy/paste reuse.
- **Risks:** Downstream may mistakenly add attribution requirements from standard MIT.
- **Study notes:** Compare with `MIT.txt`; legal obligations are intentionally lighter here.

### FILE: `sources/base-system/systemd/LICENSES/MIT.txt`
- **Purpose:** Standard MIT permissive license template.
- **Important symbols/configuration:** Mandatory inclusion of copyright + permission notice in substantial copies.
- **Dependencies:** No runtime deps; SPDX `MIT`.
- **Integration role:** Covers specific headers/scripts imported or authored under MIT terms.
- **Risks:** Frequent compliance miss is dropping notice in redistributed binaries/source bundles.
- **Study notes:** Template placeholders indicate this is canonical text storage, not attribution evidence by itself.

### FILE: `sources/base-system/systemd/LICENSES/OFL-1.1.txt`
- **Purpose:** SIL Open Font License for font assets.
- **Important symbols/configuration:** Reserved Font Name constraints; redistribution/modification allowed; font-software copyleft-like continuity.
- **Dependencies:** No runtime deps; SPDX `OFL-1.1`.
- **Integration role:** Governs documentation font assets (e.g., Heebo) distinct from code licenses.
- **Risks:** Renaming/branding violations for modified fonts; relicensing fonts under non-OFL terms is prohibited.
- **Study notes:** OFL obligations apply to font software, not documents produced with the fonts.

### FILE: `sources/base-system/systemd/LICENSES/README.md`
- **Purpose:** Project-level licensing map and policy for systemd source tree.
- **Important symbols/configuration:** SPDX-first workflow; default `LGPL-2.1-or-later`; explicit exceptions by path/component; effective-license notes for built artifacts.
- **Dependencies:** Depends on accurate SPDX tags in source files and presence of corresponding texts in `LICENSES/`.
- **Integration role:** Primary compliance index for maintainers, packagers, and auditors; links file paths to license obligations.
- **Risks:** Staleness risk if file/path exceptions change without README updates; misunderstanding “effective license” for combined binaries.
- **Study notes:** This file is the operational key for interpreting all other license texts in this directory.

### FILE: `sources/base-system/systemd/LICENSES/alg-sha1-public-domain.txt`
- **Purpose:** Attribution/history note declaring SHA-1 C implementation and modifications as public domain.
- **Important symbols/configuration:** Contributor chain with timestamps; “Public Domain” declaration.
- **Dependencies:** Mapped via internal license ref (`LicenseRef-alg-sha1-public-domain`).
- **Integration role:** Legal provenance marker for `sha1.c/.h` exceptions listed in README.
- **Risks:** Public-domain recognition varies by jurisdiction; projects often keep explicit notice to reduce ambiguity.
- **Study notes:** Minimal text, but critical for provenance continuity in audits.

### FILE: `sources/base-system/systemd/LICENSES/lookup3-public-domain.txt`
- **Purpose:** Public-domain declaration for Bob Jenkins `lookup3.c`.
- **Important symbols/configuration:** Single-line provenance statement.
- **Dependencies:** Referenced by `LicenseRef-lookup3-public-domain`.
- **Integration role:** Supports license classification of bundled hash implementation.
- **Risks:** Sparse declaration can be challenged in strict compliance environments without corroborating provenance.
- **Study notes:** Keep alongside source to preserve origin/legal intent traceability.

### FILE: `sources/base-system/systemd/LICENSES/murmurhash2-public-domain.txt`
- **Purpose:** Public-domain dedication notice for MurmurHash2.
- **Important symbols/configuration:** Author disclaimer of copyright.
- **Dependencies:** Referenced by `LicenseRef-murmurhash2-public-domain`.
- **Integration role:** Legal basis for permissive inclusion of MurmurHash2 source files.
- **Risks:** Same jurisdictional ambiguity as other public-domain statements; downstream may request fallback permissive licensing evidence.
- **Study notes:** Short text, high compliance relevance due to widespread reuse of hash primitives.

