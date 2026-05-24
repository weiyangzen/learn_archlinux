# Research: sources/graphics/mesa/licenses/GPL-1.0-or-later

Source group: `group-020671-14d078adb930`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/licenses/Apache-2.0`
- **Purpose**: Canonical Mesa license record for SPDX `Apache-2.0`, including full license text and project-specific usage constraints.
- **Important symbols/config**: `Valid-License-Identifier: Apache-2.0`, `SPDX-URL`, and a strict `Usage-Guide` requiring `SPDX-License-Identifier: Apache-2.0`.
- **Dependencies**: Depends on SPDX naming/URL conventions and Mesa’s licensing rules documentation for placement/selection.
- **Integration role**: Acts as a policy + text source for license tagging decisions in source files.
- **Risks**: Explicitly flags Apache-2.0 as **not GPL-2.0 compatible** in this repo context; misuse risk is high unless dual-licensed with a GPL2-compatible license via `OR`.
- **Study notes**: This file is not just a license text dump; the usage preface is the key operational rule for contributors.

### FILE: `sources/graphics/mesa/licenses/BSL-1.0`
- **Purpose**: Reference entry for Boost Software License 1.0 usage in Mesa.
- **Important symbols/config**: `Valid-License-Identifier: BSL-1.0`, `SPDX-URL`, required SPDX tag `SPDX-License-Identifier: BSL-1.0`.
- **Dependencies**: SPDX identifier correctness and Mesa license-tag placement conventions.
- **Integration role**: Enables consistent tagging of BSL-licensed code and preserves required attribution/disclaimer obligations.
- **Risks**: Main compliance risk is omission of required copyright/license notice in redistributions.
- **Study notes**: Very permissive license; operational burden is mostly notice retention.

### FILE: `sources/graphics/mesa/licenses/GPL-1.0-or-later`
- **Purpose**: Legacy GPLv1+ reference with Mesa-specific warning guidance.
- **Important symbols/config**: `Valid-License-Identifier: GPL-1.0-or-later`, SPDX tag requirement; usage note says GPLv1 should not be used in new code and `or-later` is needed for GPLv2 project compatibility.
- **Dependencies**: FSF GPL text semantics plus project-wide GPLv2 compatibility expectations.
- **Integration role**: Documents when/why this legacy identifier can appear and how it remains compatible in-tree.
- **Risks**: New usage could create policy/licensing friction; accidentally using `GPL-1.0-only`-style semantics would likely break compatibility expectations.
- **Study notes**: This is primarily a backward-compatibility artifact, not a preferred choice for new files.

### FILE: `sources/graphics/mesa/licenses/GPL-2.0-only`
- **Purpose**: Canonical GPLv2-only reference for files that are strictly GPL-2.0.
- **Important symbols/config**: `Valid-License-Identifier: GPL-2.0-only`, SPDX tag requirement, full GPLv2 terms.
- **Dependencies**: SPDX taxonomy and Mesa licensing placement rules.
- **Integration role**: Legal baseline for GPLv2-only code paths/components in the source tree.
- **Risks**: Confusion between `GPL-2.0-only` and `GPL-2.0-or-later` can cause downstream compatibility mistakes.
- **Study notes**: Copyleft obligations (source availability, derivative licensing terms) are central; ensure identifier precision.

### FILE: `sources/graphics/mesa/licenses/MIT`
- **Purpose**: MIT license template/reference used for permissively licensed code segments.
- **Important symbols/config**: `Valid-License-Identifier: MIT`, `SPDX-URL`, required tag `SPDX-License-Identifier: MIT`.
- **Dependencies**: SPDX compliance and comment-placement rules.
- **Integration role**: Supports lightweight permissive licensing with minimal redistribution constraints.
- **Risks**: Usual risk is dropping copyright/permission notice.
- **Study notes**: Common in mixed-license trees; easy to apply but must preserve notice text.

### FILE: `sources/graphics/mesa/licenses/SGI-B-2.0`
- **Purpose**: Reference for SGI Free Software License B v2.0.
- **Important symbols/config**: `Valid-License-Identifier: SGI-B-2.0`, required `SPDX-License-Identifier: SGI-B-2.0`, and SGI-specific attribution/non-endorsement clauses.
- **Dependencies**: SPDX consistency and Mesa placement guidance.
- **Integration role**: Captures legal terms for SGI-origin code retained in Mesa.
- **Risks**: Missing SGI notice/reference or violating name-use restriction (“no promotion/advertising use”) can create compliance issues.
- **Study notes**: Functionally permissive like MIT-style licenses, but with SGI-specific attribution wording and trademark-style restriction.

