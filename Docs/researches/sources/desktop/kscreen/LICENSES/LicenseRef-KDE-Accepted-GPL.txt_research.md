# Research: sources/desktop/kscreen/LICENSES/LicenseRef-KDE-Accepted-GPL.txt

Source group: `group-010812-cdb6f184010d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kscreen/LICENSES/CC0-1.0.txt`
- **Purpose**: Full legal text for CC0 1.0 Universal; enables near-public-domain dedication for applicable files/content.
- **Important clauses/config**:  
  - Broad waiver of copyright/related rights (Section 2).  
  - Fallback royalty-free license if waiver is invalid in some jurisdictions (Section 3).  
  - Explicit exclusions: no trademark/patent grant; strong warranty/liability disclaimer (Section 4).
- **Dependencies**: Depends on jurisdictional copyright law for enforceability boundaries.
- **Integration role**: Canonical license text used by SPDX-style references in the repo’s `LICENSES/` layout.
- **Risks**: Users may incorrectly assume patents/trademarks are covered; rights from third parties may still block use.
- **Study notes**: Key distinction is **waiver first, license fallback second**; keep this in mind when classifying permissiveness.

### `sources/desktop/kscreen/LICENSES/GPL-2.0-only.txt`
- **Purpose**: Canonical GPL v2 text with **only version 2** applicability.
- **Important clauses/config**:  
  - Copyleft on derivative distribution (Sections 2–3).  
  - Source-offer obligations for binaries (Section 3).  
  - No additional downstream restrictions (Section 6).  
  - Warranty/liability disclaimer (Sections 11–12).
- **Dependencies**: Relies on file-level license notices that explicitly choose “GPL-2.0-only”.
- **Integration role**: Legal reference target for files/components marked GPL-2.0-only.
- **Risks**: Mixing with incompatible licenses or treating it as “or later” causes compliance errors.
- **Study notes**: Operationally strictest point is binary redistribution: ensure corresponding source path/offer is valid.

### `sources/desktop/kscreen/LICENSES/GPL-2.0-or-later.txt`
- **Purpose**: GPL v2 text used when grant is **v2 or any later FSF GPL version**.
- **Important clauses/config**: Same core GPLv2 obligations as above, plus version-upgrade option via “or later” notice (Section 9 behavior).
- **Dependencies**: Requires upstream file headers/SPDX to declare “or-later” intent.
- **Integration role**: Enables future GPL-version compatibility for marked files.
- **Risks**: Confusion with GPL-2.0-only can affect relicensing/compatibility decisions in combined works.
- **Study notes**: Treat as a version-range grant; compatibility analysis must consider GPLv2 and potential later-version terms.

### `sources/desktop/kscreen/LICENSES/GPL-3.0-only.txt`
- **Purpose**: Canonical GPL v3 text with **only version 3** applicability.
- **Important clauses/config**:  
  - Strong copyleft and source conveyance requirements (Sections 4–6).  
  - Anti-tivoization / installation information for User Products (Section 6).  
  - Patent license and anti-discriminatory patent-deal protections (Section 11).  
  - Anti-DRM/circumvention protections (Section 3).
- **Dependencies**: Needs file-level notices choosing GPL-3.0-only.
- **Integration role**: Legal anchor for GPLv3-only licensed parts in repo.
- **Risks**: Incompatible assumptions with GPLv2-only components; device-distribution obligations can be missed.
- **Study notes**: Main delta vs GPLv2 is patents + installation information + anti-circumvention framework.

### `sources/desktop/kscreen/LICENSES/LGPL-2.0-or-later.txt`
- **Purpose**: LGPL v2 (library GPL) text with “or later” option; designed for libraries with weaker copyleft at link boundary.
- **Important clauses/config**:  
  - Distinguishes “work based on library” vs “work that uses library” (Sections 5–6).  
  - Allows proprietary apps to link if relinking/debugging conditions are met (Section 6).  
  - Source/object provision requirements for distributed linked executables.
- **Dependencies**: Depends on correct use in actual library components and notices marking LGPL-2.0-or-later.
- **Integration role**: Compliance reference for library-style code intended for broader link compatibility.
- **Risks**: Frequent compliance gap is failing to provide relinkable objects or equivalent mechanism.
- **Study notes**: Focus review on distribution mechanics, not just source publication.

### `sources/desktop/kscreen/LICENSES/LicenseRef-KDE-Accepted-GPL.txt`
- **Purpose**: KDE-specific proxy licensing notice extending GPLv3 “or later” selection to versions accepted by KDE e.V.
- **Important clauses/config**:  
  - Uses GPLv3 Section 14 proxy concept.  
  - Proxy authority delegated to KDE e.V. membership (or approved successor).  
  - Includes standard GPL no-warranty statement.
- **Dependencies**: Depends on GPLv3 framework and KDE governance process for accepted future versions.
- **Integration role**: Custom `LicenseRef-*` text used where KDE proxy-based later-version policy applies.
- **Risks**: Tooling/policy pipelines that only understand SPDX standard IDs may mishandle `LicenseRef-*`; legal interpretation requires acknowledging KDE proxy mechanism.
- **Study notes**: This is not a standalone license body; it is a **modifier notice** tied to GPLv3 semantics.

