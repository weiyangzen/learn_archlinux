# Research: sources/desktop/kwin/doc/windowspecific/focus-stealing-pop2top-attribute.png

Source group: `group-010931-5af2d3b583ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/doc/windowspecific/emacs-attribute.png`
- **Purpose**: Screenshot used in the Emacs workaround example to show the rule setting (`Obey geometry restrictions = No`, with `Force`).
- **Important symbols/config**: PNG raster asset (`IHDR` present); filename implies it documents a specific attribute-state UI.
- **Dependencies**: Referenced by DocBook via `fileref="emacs-attribute.png"` in `index.docbook`.
- **Integration role**: Visual aid for the “Full-screen Re-size Error” section; supports user instructions for creating a KWin rule.
- **Risks**: Binary-only blob in repo (hard to diff/review); screenshot may become UI-stale if KWin/KCM layout changes.
- **Study notes**: Validate this image against current Plasma UI if docs are being modernized.

### FILE: `sources/desktop/kwin/doc/windowspecific/emacs-info.png`
- **Purpose**: Screenshot of “Detect Window Properties” result for Emacs.
- **Important symbols/config**: PNG asset; filename indicates it captures matching metadata dialog content.
- **Dependencies**: Referenced by `fileref="emacs-info.png"` in the Emacs workaround ordered steps.
- **Integration role**: Bridges text instructions to concrete UI for window matching criteria.
- **Risks**: If class/role labels changed across Plasma versions, screenshot can mislead despite valid text.
- **Study notes**: Cross-check with current `Detect Window Properties` dialog fields (especially class/role naming).

### FILE: `sources/desktop/kwin/doc/windowspecific/focus-stealing-pop2top-attribute.png`
- **Purpose**: Screenshot illustrating focus-stealing prevention configuration to force pop-to-top behavior.
- **Important symbols/config**: PNG screenshot; semantically tied to `Focus stealing prevention = None` + `Force`.
- **Dependencies**: Referenced by `fileref="focus-stealing-pop2top-attribute.png"` in the “Force a Window to the Top” example.
- **Integration role**: Key visual evidence for a high-impact behavior rule (focus arbitration).
- **Risks**: Focus policy wording/options can change between KWin versions; stale capture risks user misconfiguration.
- **Study notes**: Verify option names/order against current KWin Rules UI before release.

### FILE: `sources/desktop/kwin/doc/windowspecific/index.docbook`
- **Purpose**: Primary DocBook source for KWin “Window Rules” documentation.
- **Important symbols/config**:
  - `<!DOCTYPE book ... kdedbx45.dtd>` and entity toggles (`addindex`, `English`).
  - Root metadata: `book id="windowspecific"`, `lang="&language;"`, date `2016-06-23`, release `Plasma 5.8`.
  - Core structure: chapters for quick start, overview, rule editor, matching, attributes, examples, workarounds, credits.
  - Key IDs/anchors: `rule-evaluation`, `window-matching`, `window-attributes`, `parameters`, `application-workarounds`.
  - Behavior parameter model: `Do Not Affect`, `Apply Initially`, `Remember`, `Force`, `Apply Now/Force Temporarily`.
- **Dependencies**:
  - KDE DocBook toolchain/entity set (`&kde;`, `&kwin;`, `&systemsettings;`, `&underFDL;`, etc.).
  - Many local PNG assets referenced through `imagedata fileref=...`.
  - External links: KDE UserBase, KDE Bugzilla, Qt regex docs.
- **Integration role**: Canonical end-user guidance for KWin rule creation and troubleshooting; image-backed tutorials.
- **Risks**:
  - Version drift: metadata says Plasma 5.8, but content mentions `kcmshell6` (mixed-era signals).
  - Link/API drift: Qt5 `QRegExp` doc URL may be outdated for modern Qt.
  - Text quality nits (typos/grammar) may reduce trust in procedural steps.
  - Heavy screenshot dependence increases maintenance burden.
- **Study notes**:
  - Good candidate for modernization pass: harmonize Plasma/KF version references, revalidate UI labels, refresh screenshots.
  - Consider adding concise “current behavior” notes where historical workaround context may have changed.

### FILE: `sources/desktop/kwin/doc/windowspecific/knotes-attribute.png`
- **Purpose**: Screenshot for the KNotes example showing “Skip Pager” attribute configuration.
- **Important symbols/config**: PNG asset; filename maps directly to the “Suppress a Window from showing on Pager” walkthrough.
- **Dependencies**: Referenced by `fileref="knotes-attribute.png"` in `index.docbook`.
- **Integration role**: Confirms exact attribute selection in a workaround-style recipe.
- **Risks**: If pager/task switcher terminology or UI placement changed, users may not find the shown controls.
- **Study notes**: Re-capture if docs are updated to current Plasma; keep naming consistent with live UI labels.

