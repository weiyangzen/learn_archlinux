# Research: sources/desktop/qtbase/src/3rdparty/freetype/docs/REUSE.toml

Source group: `group-013901-c8af3fc2c668`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/docs/GPLv2.TXT`

- **Purpose:** Canonical text of GNU GPL v2 (June 1991) shipped with bundled FreeType docs for license fulfillment.
- **Important symbols/configuration:** Defines redistribution/modification conditions (Sections 0–12), source-offer options for binaries (Section 3 a/b/c), automatic termination on violation (Section 4), no-warranty/liability disclaimer (Sections 11–12), and “v2 or later” behavior only when upstream program notice says so (Section 9).
- **Dependencies:** Legal dependency on copyright notices in source headers and distribution workflow (source bundles, written offers, notices).
- **Integration role:** Acts as compliance artifact for third-party licensing in Qt’s vendored FreeType tree.
- **Risks:** Misapplying “or later” when project is actually `GPL-2.0-only`; missing source-offer mechanics in binary redistribution; downstreams overlooking warranty disclaimer requirements.
- **Study notes:** Cross-check with package metadata (`REUSE.toml`) and actual FreeType file headers to ensure SPDX expression and distribution practice align.

## `sources/desktop/qtbase/src/3rdparty/freetype/docs/PROBLEMS`

- **Purpose:** Historical troubleshooting notes for runtime/rendering inconsistencies and specific compilation failures.
- **Important symbols/configuration:**  
  - Rendering differences tied to per-platform `ftoption.h` build options.  
  - Intel C++ 9.0 ICE workaround patch changes two cache class globals in `src/cache/ftcbasic.c` by removing `const`:
    - `ftc_basic_image_family_class`
    - `ftc_basic_image_cache_class`
- **Dependencies:** Compiler version (Intel 9.0 vs 9.1+), platform distro packaging choices, FreeType cache module internals.
- **Integration role:** Developer support doc for diagnosing issues in bundled FreeType builds used by Qt consumers.
- **Risks:** Advice is version-specific and old; blindly applying patch on newer code may be incorrect; runtime issue description (Type1/MM/CID parsing) can be mistaken as current-state guarantee.
- **Study notes:** Treat as historical context; validate against current FreeType release notes and current `ftoption.h` in the actual build environment.

## `sources/desktop/qtbase/src/3rdparty/freetype/docs/REUSE.toml`

- **Purpose:** REUSE compliance manifest mapping doc files to SPDX copyright/license metadata.
- **Important symbols/configuration:**  
  - `version = 1`  
  - Per-file `[[annotations]]` with `path`, `precedence = "override"`, `SPDX-FileCopyrightText`, `SPDX-License-Identifier`  
  - Dual-license markers like `FTL OR GPL-2.0-only` for several docs  
  - `GPLv2.TXT` marked `GPL-2.0-only`  
  - `REUSE.toml` itself marked `BSD-3-Clause` with Qt copyright
- **Dependencies:** REUSE/SPDX tooling and CI/license scanners consuming this manifest.
- **Integration role:** Central license metadata source for non-code docs in vendored FreeType subtree.
- **Risks:** Metadata drift against file contents (notably year ranges); incorrect override precedence could hide header-level license cues.
- **Study notes:** Verify consistency between this manifest and actual file text during license audits; pay attention to dual-license interpretation in downstream packaging.

## `sources/desktop/qtbase/src/3rdparty/freetype/docs/TODO`

- **Purpose:** Outstanding technical work/bug list for FreeType components, mainly CID/PostScript/PFR areas.
- **Important symbols/configuration:**  
  - Feature tasks: `stem3/counter hints`, `CIDCMap`, `track kerning`, `AFM kerning`  
  - CID bug notes reference `CID_FaceInfoRec`, top-level font matrix handling, `FDarray`, `upem` fallback `1000`
- **Dependencies:** FreeType driver architecture (CID, PFR, PostScript hinter), PostScript spec reference (PLRM 5.11.3).
- **Integration role:** Engineering backlog context for maintainers; useful for understanding known limitations in bundled FreeType.
- **Risks:** May be stale relative to current upstream status; could be misread as active Qt-maintained roadmap; potential metadata mismatch with `REUSE.toml` year range.
- **Study notes:** Use as historical signal only; confirm each item against current FreeType source/issue tracker before planning fixes.

