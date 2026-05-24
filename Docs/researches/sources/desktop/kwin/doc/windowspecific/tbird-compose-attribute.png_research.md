# Research: sources/desktop/kwin/doc/windowspecific/tbird-compose-attribute.png

Source group: `group-010934-fe5d8ae802e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/doc/windowspecific/kwin-window-matching.png`

- **Purpose:** Screenshot asset for KWin “window matching” documentation context (UI capture).
- **Important symbols/configuration:** PNG, `594x536`, `RGBA` (8-bit), SHA256 `6d6d1be0dc911c4e52a3396156be391d6c7e9fbf60035df4da44cfb286884b1a`.
- **Dependencies:** Consumed only if referenced by DocBook `<imagedata fileref="...">` in `index.docbook`; packaged through `kdoctools_create_handbook(...)` in `CMakeLists.txt`.
- **Integration role:** In current `sources/desktop/kwin/doc/windowspecific/index.docbook`, this exact filename is **not referenced**.
- **Risks:** Likely orphan/legacy asset; adds maintenance weight and drift risk if stale copies exist in translated doc trees.
- **Study notes:** Confirm whether upstream intended replacement is `kwin-rule-editor.png`/`kwin-window-attributes.png`; if unused, candidate for cleanup.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/pager-4-desktops.png`

- **Purpose:** Screenshot of virtual desktop pager used to explain “Pager” attribute.
- **Important symbols/configuration:** PNG, `261x78`, `RGB` (8-bit), SHA256 `a5379c2e6cee336824ca3d98e063df9d591a69ea35ec2c4c7256199c0e36b829`; contains `tEXt` metadata (`Created with GIMP`, create/modify date).
- **Dependencies:** DocBook image include path resolution; handbook build via kdoctools.
- **Integration role:** Referenced twice in `index.docbook` (`Arrangement & Access` section and examples note).
- **Risks:** Very small dimensions may hurt readability in modern DPI/scaled docs; UI can drift across Plasma releases.
- **Study notes:** If rendering quality is poor in output formats, consider higher-resolution recapture while keeping same semantic content.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/tbird-compose-attribute.png`

- **Purpose:** Thunderbird “Compose” rule-attribute configuration screenshot for KWin rules example.
- **Important symbols/configuration:** PNG, `739x780`, `RGB` (8-bit), SHA256 `c95f356e439ada303a5f8a951cb20a7789359a5dacf2bd730d7105c07e2fbce8`.
- **Dependencies:** Referenced through DocBook `imagedata`; output handled by kdoctools handbook build.
- **Integration role:** Referenced in `index.docbook` under **Thunderbird - Composer**, step “Enable the following attributes”.
- **Risks:** Thunderbird/KWin UI labels and layout are version-sensitive; screenshot can become misleading if fields move/rename.
- **Study notes:** Keep paired with `window-matching-tbird-compose.png` and `tbird-compose-info.png` to preserve narrative flow.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/tbird-compose-info.png`

- **Purpose:** “Detect Window Properties” info capture for Thunderbird compose window matching.
- **Important symbols/configuration:** PNG, `566x405`, `RGB` (8-bit), SHA256 `9ab88f16807218e475f58c1cbecbaa5101e1b008842f70214b6f41f0eb1b4bdd`.
- **Dependencies:** Same DocBook/kdoctools pipeline as other screenshots.
- **Integration role:** Referenced in `index.docbook` under **Thunderbird - Composer**, detection step.
- **Risks:** If role/type labels change in app or WM, matching guidance may become wrong.
- **Study notes:** Validate that checked fields shown still correspond to current recommended matching strictness.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/tbird-main-attribute.png`

- **Purpose:** Thunderbird main-window attribute rule screenshot in multi-rule example.
- **Important symbols/configuration:** PNG, `739x780`, `RGB` (8-bit), SHA256 `65edde998add0a883517ab237d602138a34a1330d67d99c2ac3618b18915ccd1`.
- **Dependencies:** DocBook image include and kdoctools handbook generation.
- **Integration role:** Referenced in `index.docbook` under **Thunderbird - Main**, attribute enablement step.
- **Risks:** KDE settings panel changes can invalidate shown control locations/values.
- **Study notes:** Should stay synchronized with nearby `window-matching-tbird-main.png` and `tbird-main-info.png`.

---

## FILE: `sources/desktop/kwin/doc/windowspecific/tbird-main-info.png`

- **Purpose:** “Detect Window Properties” screenshot for Thunderbird main window.
- **Important symbols/configuration:** PNG, `566x405`, `RGB` (8-bit), SHA256 `0e843baa7ecaaf854e1a67a1cebc1d6b6a9362c7803ca7d465c6205b43a0f006`.
- **Dependencies:** DocBook `imagedata` + kdoctools handbook build pipeline.
- **Integration role:** Referenced in `index.docbook` under **Thunderbird - Main**, detection step (window role checkbox context).
- **Risks:** Matching criteria screenshot may age badly if Thunderbird window-role metadata changes.
- **Study notes:** Re-verify against current Thunderbird role strings during future doc refreshes to avoid false rule matches.

