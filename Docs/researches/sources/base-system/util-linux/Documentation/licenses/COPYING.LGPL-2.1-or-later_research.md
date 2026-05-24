# Research: sources/base-system/util-linux/Documentation/licenses/COPYING.LGPL-2.1-or-later

Source group: `group-009225-b13051997697`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `COPYING.BSD-2-Clause`
- **Purpose**: Canonical text for the 2-clause BSD permissive license used by components in util-linux.
- **Important symbols/config**: Two redistribution conditions (retain notices in source/binary) + broad warranty/liability disclaimer.
- **Dependencies**: No code/runtime dependency; legal dependency on preserving copyright + license notice.
- **Integration role**: Referenced by files/packages marked BSD-2-Clause so downstream redistributors can satisfy notice obligations.
- **Risks**: Missing notice propagation in binary packaging/docs creates compliance violations.
- **Study notes**: Compare with BSD-3-Clause: BSD-2 omits non-endorsement clause.

### `COPYING.BSD-3-Clause`
- **Purpose**: Canonical 3-clause BSD license text.
- **Important symbols/config**: Adds clause 3 (“no endorsement using author name”) on top of BSD-2 conditions.
- **Dependencies**: Same legal-notice dependency pattern as BSD-2.
- **Integration role**: Supports components tagged BSD-3-Clause in mixed-license trees.
- **Risks**: Marketing/docs using contributor names can violate clause 3.
- **Study notes**: Functionally permissive like BSD-2 but with stricter attribution/endorsement boundaries.

### `COPYING.EUPL-1.2`
- **Purpose**: Full EUPL v1.2 copyleft license text for EU-oriented/open-source compatibility cases.
- **Important symbols/config**: Defined terms (“Work”, “Derivative Works”, “Distribution/Communication”), copyleft + source-offer obligations, compatibility clause (appendix list), jurisdiction/applicable-law clauses.
- **Dependencies**: Legal compatibility depends on appendix-listed licenses; operational dependency on making source available during distribution.
- **Integration role**: Provides authoritative legal text when util-linux files are marked EUPL-1.2.
- **Risks**: Compatibility and relicensing misunderstandings; jurisdiction/legal interpretation complexity across regions.
- **Study notes**: Key differentiator is explicit compatible-license mechanism and EU-law framing.

### `COPYING.GPL-2.0-only`
- **Purpose**: Canonical GPL v2 text for “version 2 only” licensing references.
- **Important symbols/config**: Sections 1–3 source/object redistribution rules, section 2 copyleft scope, sections 11–12 warranty/liability disclaimers.
- **Dependencies**: Compliance dependency on providing corresponding source and preserving license terms.
- **Integration role**: Used when SPDX or file headers specify `GPL-2.0-only`.
- **Risks**: Confusing `-only` vs “or later”; distribution pipelines can fail if source-offer mechanics are missing.
- **Study notes**: Text is GPLv2; enforcement semantics in repo come from per-file license identifiers, not this file alone.

### `COPYING.GPL-2.0-or-later`
- **Purpose**: Canonical GPL v2 text used for “v2 or any later GPL version” grant.
- **Important symbols/config**: Same GPLv2 body; section 9 enables choosing later FSF-published GPL versions when allowed by notice.
- **Dependencies**: Same as GPLv2 (source distribution + copyleft obligations).
- **Integration role**: Backing document for files marked `GPL-2.0-or-later`.
- **Risks**: In mixed trees, downstream may accidentally narrow to v2-only or over-assume upgrade rights.
- **Study notes**: Distinction from `GPL-2.0-only` is licensing intent/metadata, not document body.

### `COPYING.GPL-3.0-or-later`
- **Purpose**: Canonical GPL v3 text with “or later” upgrade option.
- **Important symbols/config**: Anti-tivoization/User Product installation info (sec. 6), patent provisions (sec. 11), anti-additional-restrictions (sec. 10), additional terms framework (sec. 7).
- **Dependencies**: Source + installation-information obligations for relevant conveyed products; patent-license consistency.
- **Integration role**: Legal base for components declared `GPL-3.0-or-later`.
- **Risks**: Device distribution without install keys/instructions can violate sec. 6; patent side agreements can conflict.
- **Study notes**: Stronger explicit patent/device clauses than GPLv2, important for embedded/appliance packaging.

### `COPYING.ISC`
- **Purpose**: Canonical ISC permissive license text.
- **Important symbols/config**: Very short grant (use/copy/modify/distribute) + required notice retention + warranty disclaimer.
- **Dependencies**: Minimal legal dependency: keep copyright/permission notice.
- **Integration role**: Used by ISC-licensed snippets/components.
- **Risks**: Stripping notice in vendoring/minification/binary docs causes non-compliance.
- **Study notes**: Functionally close to MIT/BSD-2 but terser.

### `COPYING.LGPL-2.1-or-later`
- **Purpose**: Canonical LGPL v2.1 text for library-oriented copyleft with linking allowances.
- **Important symbols/config**: Distinction between “work based on the Library” vs “work that uses the Library”; section 6 relinking requirements/object files/shared-library mechanism; section 3 option to convert to GPL.
- **Dependencies**: Build/distribution dependency on providing relinkable form or suitable shared-library path + source obligations.
- **Integration role**: Governs LGPL-licensed library parts in util-linux where non-(L)GPL code may link.
- **Risks**: Static linking without relink materials is a common compliance failure.
- **Study notes**: Core practical point is preserving user ability to modify/replace the LGPL library in distributed binaries.

### `COPYING.MIT`
- **Purpose**: Canonical MIT permissive license text.
- **Important symbols/config**: Broad rights grant (use/copy/modify/merge/publish/distribute/sublicense/sell) with mandatory notice inclusion and liability disclaimer.
- **Dependencies**: Only notice-preservation obligation.
- **Integration role**: Reference text for MIT-licensed files in the tree.
- **Risks**: Omitting full notice block in substantial portions during redistribution.
- **Study notes**: Similar compliance profile to ISC/BSD permissive family; simplest operational burden among listed licenses.

