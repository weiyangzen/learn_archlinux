# Research: sources/desktop/plasma-desktop/doc/kcontrol/baloo/CMakeLists.txt

Source group: `group-011793-4f433814307c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/baloo/CMakeLists.txt`

**Purpose**
- Registers and installs the Baloo KCM handbook page (`index.docbook`) as KDE documentation.

**Important symbols/configuration**
- `kdoctools_create_handbook(index.docbook ...)`: KDE DocTools macro to build/install DocBook help.
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into the English bundled docs tree.
- `SUBDIR kcontrol/baloo`: places docs under the Baloo KControl path in the help hierarchy.

**Dependencies**
- KDE ECM/KDocTools build infrastructure (macro provider).
- `index.docbook` must be valid DocBook for successful build/install.

**Integration role**
- Connects this module’s user-facing help text to Plasma desktop docs packaging and Help Center lookup.

**Risks**
- Hardcoded `/en` destination implies this file only wires the English handbook entry point; localization relies on separate translation/doc pipeline.
- Build breaks or missing help entry if `index.docbook` is renamed/moved without updating this macro.

**Study notes**
- Minimal build glue; most behavior/value is in DocBook content.
- If researching doc delivery issues, verify this macro invocation and resulting install path first.

---

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/baloo/index.docbook`

**Purpose**
- End-user handbook for Plasma’s **File Search** settings module (Baloo KCM), explaining indexing toggles and folder-scoped indexing behavior.

**Important symbols/configuration**
- Doc metadata:
- `<article id="baloo" ...>`, title `File Search`.
- `<date>2023-01-30</date>`, `<releaseinfo>Plasma 5.27</releaseinfo>`.
- UI options documented:
- `Enable File Search`
- `Also index file content`
- `Index hidden files and folders`
- Folder list mode per entry: `Indexed` / `Not indexed`
- Actions: `Start indexing a folder...` / `Stop indexing a folder...`
- Behavioral guidance:
- Default indexing is `$HOME`.
- Removable media not indexed by default.
- Hidden files defined as names starting with `.`.
- External reference:
- `https://community.kde.org/Baloo/Configuration` for advanced setups (e.g., mounts outside `$HOME`).

**Dependencies**
- KDE DocBook DTD/entities (`kdedbx45.dtd`, entities like `&systemsettings;`, `&krunner;`, `&dolphin;`, `&kde;`, `&plasma;`).
- Alignment with actual KCM UI labels and Baloo runtime behavior.

**Integration role**
- User documentation layer for the Baloo settings UI in System Settings.
- Supports discoverability of Baloo-backed search features in KRunner, Dolphin, panel search widget, and KDE apps.

**Risks**
- Documentation drift risk if UI labels or defaults change in code but handbook is not updated.
- Claims about defaults (e.g., removable media never indexed by default) must stay synchronized with Baloo/KCM implementation.
- External wiki link may change over time, reducing long-term doc reliability.

**Study notes**
- This is functional UX documentation, not implementation detail; good source for expected user-visible behavior and defaults.
- Useful for validating product intent during KCM behavior audits, especially around scope boundaries (`$HOME`, hidden files, removable media).

