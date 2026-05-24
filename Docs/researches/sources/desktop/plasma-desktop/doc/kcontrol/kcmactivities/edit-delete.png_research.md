# Research: sources/desktop/plasma-desktop/doc/kcontrol/kcmactivities/edit-delete.png

Source group: `group-011798-14ba4e180424`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/doc/kcontrol/kcmactivities/CMakeLists.txt`

- **Purpose**: Installs the KCM Activities handbook from DocBook into KDE’s bundled documentation tree.
- **Important symbols/config**:
  - `kdoctools_create_handbook(index.docbook ...)`: KDocTools macro that builds/installs handbook docs.
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: hardcodes English install locale path.
  - `SUBDIR kcontrol/kcmactivities`: published doc subpath.
- **Dependencies**: KDE ECM/KDocTools CMake modules and a valid `index.docbook` in this directory.
- **Integration role**: Connects this doc set to Plasma Desktop’s documentation packaging/install pipeline.
- **Risks**:
  - Locale path is explicitly `en`; translation install wiring must happen elsewhere.
  - If `index.docbook` schema/content breaks, handbook generation fails during build/install.
- **Study notes**: Verify where translated handbooks are built/installed and whether this file is intentionally English-only.

---

## `sources/desktop/plasma-desktop/doc/kcontrol/kcmactivities/configure.png`

- **Purpose**: UI icon/screenshot asset referenced inline in handbook text for the “configure activity” action.
- **Important symbols/config**:
  - PNG metadata shows creation/modification timestamp (`2019-08-13`) and `Software=www.inkscape.org`.
  - Image is referenced by `fileref="configure.png"` in `index.docbook`.
- **Dependencies**: Consumed by DocBook handbook generation; must remain at expected relative path/filename.
- **Integration role**: Visual cue inside the Activities documentation for overlay configure button.
- **Risks**:
  - Binary asset can drift from current UI behavior/look.
  - No textual fallback embedded in image itself; accessibility depends on surrounding prose.
- **Study notes**: Compare against current Plasma UI to detect stale documentation visuals.

---

## `sources/desktop/plasma-desktop/doc/kcontrol/kcmactivities/edit-delete.png`

- **Purpose**: Small UI icon/screenshot asset used to illustrate the delete/remove activity control.
- **Important symbols/config**:
  - Referenced via `fileref="edit-delete.png"` in DocBook.
  - Binary PNG; dimensions appear small (icon-like) from header dump.
- **Dependencies**: Same DocBook/KDocTools asset resolution path requirements as other images.
- **Integration role**: Supports user-facing instruction for removing an activity.
- **Risks**:
  - Potential mismatch if icon theme/action glyph changed in newer Plasma versions.
  - If file is missing/renamed, handbook image link breaks at build/render time.
- **Study notes**: Confirm rendered docs still show this clearly at handbook scale.

---

## `sources/desktop/plasma-desktop/doc/kcontrol/kcmactivities/index.docbook`

- **Purpose**: Primary user manual page for the Activities KCM in System Settings.
- **Important symbols/config**:
  - Doc type: KDE DocBook 4.5 variant (`kdedbx45.dtd`).
  - Article identity: `<article id="kcmactivities">`, `<title>Activities</title>`.
  - Versioning metadata: `<date>2021-04-12</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
  - Language entity setup: `% English "INCLUDE"` and `lang="&language;"`.
  - Internal anchors: `activities-main`, `activities-switching`.
  - Embedded media refs: `configure.png`, `edit-delete.png`.
- **Dependencies**:
  - KDE DocBook toolchain/entity resolution.
  - External help link: `help:/fundamentals/shortcuts.html`.
  - Runtime conceptual dependency on Plasma Activities features (privacy toggle, switching shortcuts, per-activity desktop memory).
- **Integration role**: Canonical explanatory content installed by the companion CMake rule and shown through KDE help system.
- **Risks**:
  - **Staleness risk**: release info is Plasma 5.20-era; behavior/UI may differ in later Plasma.
  - **UI coupling**: text references specific controls/dialog labels that can drift.
  - **Doc validity risk** if entity/DTD assumptions change in tooling.
- **Study notes**:
  - Cross-check described options with current KCM implementation (especially privacy tracking and switching behavior).
  - Validate that anchor structure and links still resolve in generated handbook output.

