# Research: sources/multimedia/libcamera/LICENSES/Linux-syscall-note.txt

Source group: `group-025350-3eeb7a372589`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/LICENSES/Apache-2.0.txt`
- **Purpose:** Canonical Apache-2.0 license text for files/components under that license.
- **Important clauses:** Broad copyright grant, explicit patent grant with patent-retaliation termination, redistribution conditions (`LICENSE` + change notices + preserve notices + `NOTICE` handling), contribution default licensing.
- **Dependencies:** Legal dependency on preserving accompanying copyright/NOTICE metadata in licensed files.
- **Integration role:** Reference text used by SPDX/compliance workflows for third-party and mixed-license distribution.
- **Risks:** Missing `NOTICE` propagation or patent-termination misunderstanding can create compliance exposure.
- **Study notes:** Apache-2.0 is permissive but more procedural than MIT/BSD because of `NOTICE` and patent language.

### `sources/multimedia/libcamera/LICENSES/BSD-2-Clause.txt`
- **Purpose:** Template for BSD 2-Clause (“Simplified BSD”) licensed material.
- **Important clauses:** Keep copyright + license text in source/binary redistributions; warranty/liability disclaimer.
- **Dependencies:** Requires attribution retention in distributed source/docs.
- **Integration role:** Supports permissive-licensed code/docs in the tree.
- **Risks:** Omitting the notice in binary docs is a common packaging failure.
- **Study notes:** No patent grant and no non-endorsement clause (unlike BSD-3-Clause).

### `sources/multimedia/libcamera/LICENSES/BSD-3-Clause.txt`
- **Purpose:** Template for BSD 3-Clause licensed material.
- **Important clauses:** BSD-2 obligations plus explicit non-endorsement restriction (no use of author/contributor names for promotion).
- **Dependencies:** Same attribution/documentation retention requirements as BSD-2.
- **Integration role:** Tracks components requiring the extra endorsement restriction.
- **Risks:** Marketing/docs may accidentally violate clause 3.
- **Study notes:** Functionally permissive, but slightly stricter than BSD-2 in branding use.

### `sources/multimedia/libcamera/LICENSES/CC-BY-4.0.txt`
- **Purpose:** Creative Commons Attribution 4.0 text (typically for docs/media, not code).
- **Important clauses:** Attribution requirements, modification indication, no downstream extra restrictions, no patent/trademark grant, termination/reinstatement mechanics.
- **Dependencies:** Needs attribution metadata/URI from licensors to satisfy conditions.
- **Integration role:** Likely for non-code assets (documentation, diagrams, media) in or around libcamera sources.
- **Risks:** Using CC licenses for software code can confuse compliance expectations.
- **Study notes:** Strong attribution regime; includes database-rights treatment.

### `sources/multimedia/libcamera/LICENSES/CC-BY-SA-4.0.txt`
- **Purpose:** Creative Commons Attribution-ShareAlike 4.0 text.
- **Important clauses:** CC-BY obligations plus **ShareAlike**: adaptations must be under BY-SA-compatible terms.
- **Dependencies:** Attribution data plus adapter-license compatibility handling.
- **Integration role:** For share-alike media/docs where derivative openness is required.
- **Risks:** Incompatible relicensing of adapted content is a key failure mode.
- **Study notes:** Not generally suitable for software source licensing; stronger copyleft effect for content.

### `sources/multimedia/libcamera/LICENSES/CC0-1.0.txt`
- **Purpose:** CC0 public-domain dedication text with fallback permissive license.
- **Important clauses:** Waiver of copyright/related rights to fullest extent; fallback license if waiver invalid; explicit patent/trademark carve-outs.
- **Dependencies:** None operational; legal effect depends on jurisdiction.
- **Integration role:** Useful for metadata/examples/test data intended for maximum reuse.
- **Risks:** Teams may incorrectly assume patent rights are granted (they are not).
- **Study notes:** Most permissive posture here, but not identical to “all rights waived” in every jurisdiction.

### `sources/multimedia/libcamera/LICENSES/GPL-2.0+.txt`
- **Purpose:** GPLv2 text used for the legacy SPDX form `GPL-2.0+` (“v2 or later”).
- **Important clauses:** Strong copyleft, source-offer obligations for binaries, no additional restrictions, termination on non-compliance.
- **Dependencies:** Compliance processes must track complete corresponding source and offer mechanics.
- **Integration role:** Supports components tagged with older “plus” notation.
- **Risks:** Tooling ambiguity if mixing deprecated `GPL-2.0+` with modern `GPL-2.0-or-later`.
- **Study notes:** Semantically aligned with “or-later” intent, but naming is older.

### `sources/multimedia/libcamera/LICENSES/GPL-2.0-only.txt`
- **Purpose:** GPL version 2 **only** canonical text.
- **Important clauses:** Same GPLv2 obligations, but no upgrade to later GPL versions.
- **Dependencies:** Distribution must provide compliant source path/offer and preserve GPL terms.
- **Integration role:** Critical distinction for files explicitly restricted to v2-only.
- **Risks:** Accidental treatment as “or later” can cause licensing conflicts.
- **Study notes:** Version-bound copyleft can constrain combination with other copyleft assets.

### `sources/multimedia/libcamera/LICENSES/GPL-2.0-or-later.txt`
- **Purpose:** GPLv2 text for SPDX `GPL-2.0-or-later`.
- **Important clauses:** GPLv2 base terms plus recipient option to use later GPL versions.
- **Dependencies:** Same source-distribution and restriction rules as GPLv2.
- **Integration role:** Used where maintainers permit forward GPL compatibility.
- **Risks:** Misclassification as `-only` changes legal compatibility outcomes.
- **Study notes:** Content text matches GPLv2; “or-later” meaning comes from identifier/notice context.

### `sources/multimedia/libcamera/LICENSES/GPL-2.0.txt`
- **Purpose:** Generic GPLv2 license text copy.
- **Important clauses:** Standard GPLv2 copyleft and source-availability obligations.
- **Dependencies:** Must be paired with clear per-file notice to resolve `only` vs `or-later`.
- **Integration role:** Backward-compatible license text reference for legacy notices/tooling.
- **Risks:** SPDX ambiguity (`GPL-2.0` historically ambiguous/deprecated in many workflows).
- **Study notes:** Prefer explicit `GPL-2.0-only` or `GPL-2.0-or-later` tags in metadata.

### `sources/multimedia/libcamera/LICENSES/LGPL-2.1-or-later.txt`
- **Purpose:** LGPL 2.1+ text for library-style weak copyleft.
- **Important clauses:** Modifications to the library stay LGPL; allows linking from non-(L)GPL apps if relinking/debug conditions are met; source/object requirements for redistribution.
- **Dependencies:** Build/distribution process must preserve relinkability path (shared linking or object files/offers).
- **Integration role:** Fits library components intended for broader ecosystem linkage.
- **Risks:** Static linking and incomplete relink materials are common compliance issues.
- **Study notes:** Important distinction between “work based on library” vs “work that uses library.”

### `sources/multimedia/libcamera/LICENSES/Linux-syscall-note.txt`
- **Purpose:** Linux syscall exception note (Linus Torvalds) clarifying normal syscall use is not a derivative work.
- **Important clauses:** Kernel GPL interpreted as v2 for kernel code unless explicitly stated otherwise.
- **Dependencies:** Typically combined with GPL expressions (e.g., `GPL-2.0 WITH Linux-syscall-note`).
- **Integration role:** Legal clarification for kernel-adjacent headers/interfaces used by user programs.
- **Risks:** Misapplying this note outside kernel-context files.
- **Study notes:** This is an exception note, not a standalone software license.

### `sources/multimedia/libcamera/LICENSES/MIT.txt`
- **Purpose:** MIT license template text.
- **Important clauses:** Broad rights (use/copy/modify/sublicense/sell), mandatory notice inclusion, warranty/liability disclaimer.
- **Dependencies:** Preserve copyright + permission notice in redistributed copies/substantial portions.
- **Integration role:** Baseline permissive license option for code/assets.
- **Risks:** Notice stripping in minified/binary distributions.
- **Study notes:** Very short permissive license; no explicit patent grant language (unlike Apache-2.0).

