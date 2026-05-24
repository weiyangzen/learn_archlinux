# Research: sources/desktop/plasma-desktop/doc/kcontrol/mouse/CMakeLists.txt

Source group: `group-011803-1462a12b2f27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/doc/kcontrol/mouse/CMakeLists.txt`

**Purpose**
- Defines installation/build rule for the Mouse KCM handbook documentation.

**Important symbols / configuration**
- `kdoctools_create_handbook(index.docbook ...)`: KDE DocTools macro that processes `index.docbook` into installed help content.
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into bundled docs under English locale.
- `SUBDIR kcontrol/mouse`: registers help path segment for this module.

**Dependencies**
- KDE ECM / KDocTools CMake infrastructure (macro availability).
- `index.docbook` must exist and be valid DocBook.

**Integration role**
- Connects source doc file to KDE help packaging, enabling runtime help lookup for the Mouse settings module.

**Risks**
- Hardcoded `/en` destination means localization requires separate language-specific build/install handling elsewhere.
- Doc install path and DocBook IDs/links must stay consistent with module/help URL expectations.

**Study notes**
- Verify where translated handbooks are wired in this repo (likely sibling doc dirs or higher-level CMake logic).
- Check generated help URL mapping against `help:/kcontrol/mouse/...` conventions.

---

### `sources/desktop/plasma-desktop/doc/kcontrol/mouse/index.docbook`

**Purpose**
- User-facing handbook page for the Plasma System Settings Mouse module (pointing-device behavior configuration).

**Important symbols / configuration**
- DocBook root: `<article id="mouse" lang="&language;">` identifies this handbook page and language substitution.
- Metadata: `<date>2021-04-06</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`.
- Key documented options:
  - `Left handed mouse`
  - `Press left and right buttons for middle-click`
  - `Pointer speed` (`term id="peripherals-mouse-acceleration"`)
  - `Pointer acceleration` (`Standard` vs `None`)
  - `Scrolling: Invert scroll direction`
- Cross-module note links single/double click behavior to `help:/kcontrol/workspaceoptions/index.html`.

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE entity sets/macros used in text (`&systemsettings;`, `&plasma;`, `&MMB;`, author entities).
- KDocTools processing from CMake rule.

**Integration role**
- Provides contextual help aligned with GUI controls in the Mouse KCM.
- The internal term ID (`peripherals-mouse-acceleration`) may support deep links/anchors from UI or docs.

**Risks**
- Potential drift between documented controls and actual UI behavior over Plasma versions.
- Reference to historical move in Plasma 5.13 may become stale or confusing if module names/paths change again.
- Entity or DTD mismatch can break doc build.

**Study notes**
- Compare this doc with current KCM option set to detect documentation lag.
- Check whether Wayland/X11 backend differences affect accuracy of acceleration/speed descriptions.
- Validate cross-link target (`workspaceoptions`) still resolves in installed help tree.

