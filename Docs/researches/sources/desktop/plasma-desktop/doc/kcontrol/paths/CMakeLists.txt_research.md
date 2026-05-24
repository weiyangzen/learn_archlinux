# Research: sources/desktop/plasma-desktop/doc/kcontrol/paths/CMakeLists.txt

Source group: `group-011804-e4ca582dd128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/paths/CMakeLists.txt`

- **Purpose:** Installs the `paths` handbook page for KDE docs.
- **Important symbols/configuration:**
  - `kdoctools_create_handbook(index.docbook ...)`
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`
  - `SUBDIR kcontrol/paths`
- **Dependencies:**
  - KDE ECM/KDocTools CMake macro `kdoctools_create_handbook`.
  - Build-time doc toolchain that processes DocBook.
- **Integration role:** Wires this module’s documentation into the Plasma desktop docs install tree under the `kcontrol/paths` section.
- **Risks:**
  - Hardcoded `/en` destination means non-English docs require separate wiring.
  - If macro behavior or KDE doc install vars change, docs may silently stop installing in expected location.
- **Study notes:**
  - Confirm whether translated `index.docbook` variants are handled elsewhere.
  - Validate installed output path in packaging artifacts.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/paths/index.docbook`

- **Purpose:** User-facing handbook article for configuring Plasma “Locations” paths (Desktop/Documents/Downloads/Videos/Pictures/Music).
- **Important symbols/configuration:**
  - `<article id="paths" ...>` defines the doc identity.
  - Doc metadata: `<date>2021-09-05</date>`, `<releaseinfo>Plasma 5.22</releaseinfo>`.
  - Screenshot link: `<imagedata fileref="paths.png" format="PNG"/>`.
  - Behavior note: automounted-at-login drives are not valid persisted targets and revert on restart.
- **Dependencies:**
  - KDE DocBook DTD `kdedbx45.dtd` and KDE entity set (e.g., `&plasma;`, `&kde;`).
  - `paths.png` asset in same directory.
- **Integration role:** Provides canonical help text for the System Settings/KControl “Locations” module, including user decision flow when changing folders (move content vs keep in place).
- **Risks:**
  - Metadata is tied to Plasma 5.22; content may drift from current UI/behavior.
  - Screenshot/UI wording may become stale after KCM redesign.
  - Path semantics may vary by distro/XDG setup; doc is generic and may omit edge cases.
- **Study notes:**
  - Cross-check with actual KCM implementation and current XDG user-dir handling.
  - Re-verify automount constraint and “Apply” dialog behavior in current Plasma versions.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/paths/paths.png`

- **Purpose:** Visual screenshot used by the handbook article.
- **Important symbols/configuration:**
  - Referenced by filename `paths.png` from `index.docbook`.
  - Binary PNG asset (not source code).
- **Dependencies:**
  - Must remain colocated with `index.docbook` for doc build/rendering.
  - Consumed by KDE docs generation/runtime handbook viewer.
- **Integration role:** Anchors the textual explanation with concrete UI context.
- **Risks:**
  - High chance of UI drift (theme/layout/buttons) over time.
  - Binary assets can bloat doc package size if not optimized.
  - If renamed/moved, doc build may keep passing but runtime image reference can break depending on tooling checks.
- **Study notes:**
  - Re-capture screenshot when KCM UI changes.
  - Verify image renders in generated handbook output (not just source presence).

