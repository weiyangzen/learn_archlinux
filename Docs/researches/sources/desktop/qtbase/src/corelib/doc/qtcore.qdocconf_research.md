# Research: sources/desktop/qtbase/src/corelib/doc/qtcore.qdocconf

Source group: `group-014138-3eb6840c8f83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/doc/REUSE.toml`

**Purpose**
- Defines REUSE SPDX annotation rules for QtCore documentation assets, assigning copyright and license metadata by path pattern.

**Important symbols/configuration**
- `version = 1`: REUSE spec file format version.
- `[[annotations]]` blocks with:
  - `path`: glob targets (`snippets/**`, `**qdocinc`, `**/images/**`, specific doc config/include paths).
  - `precedence = "closest"`: nearest matching rule wins.
  - `SPDX-FileCopyrightText`
  - `SPDX-License-Identifier` with multi-license expressions (`OR` chains).

**Dependencies**
- Depends on REUSE tooling/SPDX-aware compliance checks interpreting TOML + glob patterns.
- Implicitly depends on repository path layout matching these patterns.

**Integration role**
- Compliance layer for doc subtree licensing.
- Separates licensing by content type:
  - snippets: commercial or BSD-3-Clause
  - qdoc includes/images: commercial or GFDL-1.3 (no invariants)
  - `qtcore.qdocconf`: BSD-3-Clause
  - `include/QtCoreDoc`: commercial/LGPL/GPL options

**Risks**
- Pattern drift: moved/renamed files may miss intended annotations.
- `closest` precedence can cause subtle overrides if new nested rules are added later.
- Mixed-license expressions require downstream packagers to choose compatible terms carefully.

**Study notes**
- Verify coverage with REUSE lint/check outputs.
- Cross-check that each special-case file path still exists and is intentional.
- Track this with doc directory refactors to avoid silent compliance gaps.

---

## `sources/desktop/qtbase/src/corelib/doc/qtcore.qdocconf`

**Purpose**
- QDoc configuration for building Qt Core reference documentation and Qt Help Project output.

**Important symbols/configuration**
- Includes shared defaults:
  - `qt-module-defaults.qdocconf`
  - `exampleurl-qtbase.qdocconf`
- Core identity:
  - `project = QtCore`, `description`, `version = $QT_VERSION`
  - `moduleheader = QtCoreDoc`
- Visibility and parsing controls:
  - `internalfilepatterns` regex allowing Android private headers exposure exception.
  - `includepaths += ./include`
- Qt Help output (`qhp.*`):
  - file/namespace/virtual folder/index metadata
  - subprojects: `manual`, `examples`, `classes` with selectors/sorting
- Linking/build graph:
  - `url.sources.rootdir = ../../..`
  - `depends = *` (full doc-module dependency for inheritance completeness)
  - `tagfile = ../../../doc/qtcore/qtcore.tags`
- Input roots:
  - `sourcedirs`, `exampledirs`, `imagedirs`
  - `excludedirs`, `excludefiles` (including `qtestsupport_core.cpp`)
- Build define:
  - `defines += QT_BUILD_CORE_LIB`
- Navigation metadata:
  - landing/class pages and TOC title behavior
- Quality gate:
  - `reportmissingalttextforimages = true`
  - `warninglimit = 0`
- Curated showcase:
  - `manifestmeta.highlighted.names` list of highlighted examples.

**Dependencies**
- Requires QDoc toolchain and Qt doc include files from `$QT_INSTALL_DOCS`.
- Consumes source/examples across multiple qtbase subtrees and selected tools/android paths.
- Uses Qt version macros (`$QT_VERSION`, `$QT_VERSION_TAG`) resolved by build/doc environment.

**Integration role**
- Central doc build contract for QtCore module: content discovery, categorization, navigation, help packaging, and cross-module inheritance resolution.
- Bridges code/docs/examples into a single published module doc set.

**Risks**
- `depends = *` can increase coupling/build cost and may hide overly broad dependency assumptions.
- Broad `sourcedirs`/`exampledirs` can pull unintended docs if structure changes.
- `warninglimit = 0` may fail builds on any warning; good for quality, but brittle in CI if new warnings appear.
- Regex-based `internalfilepatterns` behavior is easy to misread and can accidentally expose/hide APIs if naming conventions shift.
- Hardcoded relative paths are sensitive to directory moves.

**Study notes**
- Validate which pages are included via QDoc dry runs and selector outputs (`class`, `example`, `manual`).
- Inspect generated QHP namespace/version behavior across Qt version bumps.
- Review exclusion rationale periodically, especially one-off `excludefiles`.
- Treat alt-text enforcement as accessibility policy; monitor warning sources to keep doc CI green.

