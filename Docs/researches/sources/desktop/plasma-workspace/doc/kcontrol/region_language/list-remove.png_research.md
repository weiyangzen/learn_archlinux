# Research: sources/desktop/plasma-workspace/doc/kcontrol/region_language/list-remove.png

Source group: `group-012535-d7486757e7c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/doc/kcontrol/region_language/CMakeLists.txt`
- **Purpose:** Build/install hook for the Region & Language handbook.
- **Important symbols/config:** `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/region_language)`.
- **Dependencies:** KDE ECM/KDocTools macros; `index.docbook` must exist and be valid DocBook.
- **Integration role:** Registers this doc set into KDE’s bundled docs under English locale path and KControl subdir.
- **Risks:** Hardcoded `/en` destination can hide localization packaging assumptions; broken DocBook will fail doc build/install.
- **Study notes:** If doc structure or module name changes, update `SUBDIR`; if localization packaging changes, review install destination strategy.

## `sources/desktop/plasma-workspace/doc/kcontrol/region_language/go-top.png`
- **Purpose:** UI icon asset referenced in the handbook for “move language up/top” action.
- **Important symbols/config:** PNG, indexed color (`color type 3`), `22x22` from IHDR; includes Inkscape metadata (`tEXt Software`, create/modify timestamps).
- **Dependencies:** Referenced by `index.docbook` via `fileref="go-top.png"`.
- **Integration role:** Visual aid in inline media object for language priority ordering instructions.
- **Risks:** Icon may become visually outdated if actual UI icon theme/action changes; indexed small asset may not scale well in HiDPI docs.
- **Study notes:** Validate that this icon still matches current System Settings UI semantics and iconography.

## `sources/desktop/plasma-workspace/doc/kcontrol/region_language/index.docbook`
- **Purpose:** Main end-user documentation page for Plasma Region and Language KCM.
- **Important symbols/config:**
  - DocBook article id: `region_language`.
  - Metadata: `<date>2022-06-23</date>`, `<releaseinfo>Plasma 5.26</releaseinfo>`.
  - Localization entities and KDE DocBook DTD usage.
  - Embedded icon references: `list-remove.png`, `go-top.png`.
  - Config path noted: `~/.config/plasma-localerc`.
- **Dependencies:** KDE DocBook entity set/macros, referenced PNG assets, handbook build macro from CMake.
- **Integration role:** User-facing canonical explanation of language/locale behavior, including the 5.26 merge of language + formats.
- **Risks:** High doc-drift risk as KCM behavior/UI evolves (button labels, workflow, defaults); version/date may now be stale; icon-based instructions can break with UI redesign.
- **Study notes:** Cross-check against current Plasma behavior for:
  - “Add more…” flow and fallback language behavior.
  - Automatic locale coupling introduced in 5.26.
  - Whether `plasma-localerc` path and migration behavior remain accurate.

## `sources/desktop/plasma-workspace/doc/kcontrol/region_language/list-remove.png`
- **Purpose:** UI icon asset used to document language removal action.
- **Important symbols/config:** PNG truecolor (`color type 2`), `33x33` from IHDR.
- **Dependencies:** Referenced by `index.docbook` via `fileref="list-remove.png"`.
- **Integration role:** Inline instructional icon paired with text describing language list removal.
- **Risks:** Potential mismatch with current UI icon/button; fixed-size raster can render inconsistently across doc viewers/scales.
- **Study notes:** Confirm visual/action parity with current KCM remove control and icon theme conventions.

