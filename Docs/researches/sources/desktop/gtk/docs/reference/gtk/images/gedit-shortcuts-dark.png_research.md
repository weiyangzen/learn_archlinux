# Research: sources/desktop/gtk/docs/reference/gtk/images/gedit-shortcuts-dark.png

Source group: `group-010427-ef443df175ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/docs/reference/gtk/images/flow-box.ui`
- **Purpose:** GtkBuilder UI snippet demonstrating `GtkFlowBox` layout/selection behavior for docs imagery.
- **Important symbols/config:** `GtkWindow` undecorated/resizable=false; styled outer `GtkBox` (`frame`, `shadow`, `background`); `GtkFlowBox` with `min/max-children-per-line=2`, `selection-mode=browse`; mixed child types (`GtkLabel`, `GtkButton`, explicit `GtkFlowBoxChild` containing `GtkBox` + `GtkCheckButton`).
- **Dependencies:** GTK widget classes and style classes expected from GTK theme/CSS in doc screenshot pipeline.
- **Integration role:** Source scene used to render documentation image(s) showing FlowBox behavior and child wrapping.
- **Risks:** Theme/style drift changes screenshot appearance; explicit child composition may age if FlowBox defaults or style classes change.
- **Study notes:** Good minimal example of implicit vs explicit `GtkFlowBoxChild` usage in one file.

---

### `sources/desktop/gtk/docs/reference/gtk/images/focus.png`
- **Purpose:** Pre-rendered PNG asset for GTK docs (focus-related visual example by filename).
- **Important symbols/config:** Binary PNG (`IHDR` ~74×72, RGB).
- **Dependencies:** PNG consumed by docs build/rendering; theme-specific look baked in.
- **Integration role:** Static illustration in reference docs.
- **Risks:** Non-source binary: hard to diff semantically; may stale if focus visuals/theme change.
- **Study notes:** If replacing, regenerate from matching UI/theme conditions.

---

### `sources/desktop/gtk/docs/reference/gtk/images/folder.png`
- **Purpose:** Static docs image for folder-related visual.
- **Important symbols/config:** PNG (`IHDR` 48×48, RGBA).
- **Dependencies:** Docs image inclusion.
- **Integration role:** Icon/screenshot asset in GTK reference pages.
- **Risks:** Binary-only review; possible mismatch with current icon theme language.
- **Study notes:** Likely intended as canonical small icon-sized sample.

---

### `sources/desktop/gtk/docs/reference/gtk/images/font-button-dark.png`
- **Purpose:** Dark-theme rendered screenshot of font button example.
- **Important symbols/config:** PNG (`IHDR` 280×120).
- **Dependencies:** Paired with `font-button.ui`; dark theme rendering environment.
- **Integration role:** Theme variant asset for docs.
- **Risks:** Can desync from light variant or UI source if regenerated inconsistently.
- **Study notes:** Keep naming and dimensions aligned with light counterpart for doc switching/layout.

---

### `sources/desktop/gtk/docs/reference/gtk/images/font-button.png`
- **Purpose:** Light/default-theme rendered screenshot of font button example.
- **Important symbols/config:** PNG (`IHDR` 280×120).
- **Dependencies:** Generated from/associated with `font-button.ui`.
- **Integration role:** Primary visual for font button docs.
- **Risks:** Binary drift; potential inconsistency vs current GTK style.
- **Study notes:** Compare with `font-button-dark.png` when validating theme parity.

---

### `sources/desktop/gtk/docs/reference/gtk/images/font-button.ui`
- **Purpose:** GtkBuilder scene for demonstrating `GtkFontButton`.
- **Important symbols/config:** Undecorated fixed-size window (280×120), styled frame/shadow/background container, centered vertical `GtkBox`, `GtkFontButton` with `font-desc="Sans Serif 10"`, label `"Font Button"`.
- **Dependencies:** GTK widget set, theme CSS classes (`shadow`, `background`, `frame`, `nobackground`).
- **Integration role:** Render source for font-button screenshot assets (light/dark).
- **Risks:** Hardcoded font descriptor may vary by system font availability; visual output theme-dependent.
- **Study notes:** Clean reference for centered control + caption composition.

---

### `sources/desktop/gtk/docs/reference/gtk/images/fontchooser-dark.png`
- **Purpose:** Dark-theme screenshot of font chooser dialog for docs.
- **Important symbols/config:** PNG (`IHDR` 279×330).
- **Dependencies:** Paired with `fontchooser.ui` and dark theme runtime.
- **Integration role:** Dark variant documentation image.
- **Risks:** Theme/version changes can make screenshot outdated vs runtime.
- **Study notes:** Dimension parity with light variant suggests interchangeable docs placement.

---

### `sources/desktop/gtk/docs/reference/gtk/images/fontchooser.png`
- **Purpose:** Light/default-theme screenshot of font chooser dialog.
- **Important symbols/config:** PNG (`IHDR` 279×330).
- **Dependencies:** Generated from/associated with `fontchooser.ui`.
- **Integration role:** Main doc visual for font chooser.
- **Risks:** Static binary can diverge from current widget behavior/appearance.
- **Study notes:** Use alongside dark version for theme-specific docs examples.

---

### `sources/desktop/gtk/docs/reference/gtk/images/fontchooser.ui`
- **Purpose:** Minimal GtkBuilder definition of `GtkFontChooserDialog`.
- **Important symbols/config:** `default-width=200`, `default-height=300`, `title="Font Chooser Dialog"`.
- **Dependencies:** GTK dialog class and rendering pipeline.
- **Integration role:** Source scene used to produce font chooser screenshots.
- **Risks:** Minimal config means visuals largely inherited from GTK defaults/theme; defaults may shift.
- **Study notes:** Good baseline dialog-only fixture.

---

### `sources/desktop/gtk/docs/reference/gtk/images/frame-dark.png`
- **Purpose:** Dark-theme screenshot for frame widget example.
- **Important symbols/config:** PNG (`IHDR` 280×120).
- **Dependencies:** Paired with `frame.ui` scene and dark theme.
- **Integration role:** Dark docs asset.
- **Risks:** Potential mismatch with `frame.png` or `frame.ui` after UI/theme changes.
- **Study notes:** Keep synchronized with light variant during updates.

---

### `sources/desktop/gtk/docs/reference/gtk/images/frame-gap.png`
- **Purpose:** Static docs image likely illustrating frame gap/label notch behavior.
- **Important symbols/config:** PNG (`IHDR` ~66×71).
- **Dependencies:** Docs inclusion.
- **Integration role:** Supplementary visual in frame-related docs.
- **Risks:** Binary-only maintenance; unclear provenance from current UI sources.
- **Study notes:** Filename implies specific rendering artifact demonstration rather than generic frame screenshot.

---

### `sources/desktop/gtk/docs/reference/gtk/images/frame.png`
- **Purpose:** Light/default-theme screenshot for frame example.
- **Important symbols/config:** PNG (`IHDR` 280×120).
- **Dependencies:** Associated with `frame.ui`.
- **Integration role:** Primary frame visual in docs.
- **Risks:** Static image can lag actual widget style/metrics.
- **Study notes:** Compare with dark variant and `frame-gap.png` to understand full frame documentation set.

---

### `sources/desktop/gtk/docs/reference/gtk/images/frame.ui`
- **Purpose:** GtkBuilder fixture demonstrating `GtkFrame`.
- **Important symbols/config:** Undecorated non-resizable 280×120 window; outer styled `GtkBox`; inner `GtkFrame` with 10px margins all sides, `hexpand/vexpand=1`, fill alignment, `label="Frame"`.
- **Dependencies:** GTK `GtkFrame`, theme CSS classes (`shadow`, `background`, `frame`, `nobackground`).
- **Integration role:** Render source for frame screenshots (light/dark).
- **Risks:** Visual sensitive to theme and frame title rendering changes.
- **Study notes:** Explicit margins make screenshot composition stable across themes.

---

### `sources/desktop/gtk/docs/reference/gtk/images/frames.png`
- **Purpose:** Static docs image for multiple frame states/examples (by plural filename).
- **Important symbols/config:** PNG (`IHDR` ~160×160).
- **Dependencies:** Docs asset pipeline.
- **Integration role:** Composite/support image in frame documentation.
- **Risks:** No editable source in this file; semantic diffs difficult.
- **Study notes:** Likely complements `frame.ui` single-frame scene with broader variants.

---

### `sources/desktop/gtk/docs/reference/gtk/images/gedit-shortcuts-dark.png`
- **Purpose:** Dark-theme screenshot of a `GtkShortcutsWindow` modeled after gedit shortcuts.
- **Important symbols/config:** PNG (`IHDR` 885×633).
- **Dependencies:** Paired with `gedit-shortcuts.ui`; dark theme rendering.
- **Integration role:** Dark docs image for shortcuts window documentation.
- **Risks:** Large binary; can go stale as shortcut labels/translations evolve.
- **Study notes:** Check consistency with light counterpart and `.ui` content when refreshing.

---

### `sources/desktop/gtk/docs/reference/gtk/images/gedit-shortcuts.png`
- **Purpose:** Light/default-theme screenshot of gedit-like shortcuts window.
- **Important symbols/config:** PNG (`IHDR` 885×633).
- **Dependencies:** Associated with `gedit-shortcuts.ui`.
- **Integration role:** Main shortcuts window documentation visual.
- **Risks:** Text/content can drift from `.ui` if regenerated from different revision/locale.
- **Study notes:** Because it is text-heavy, regression checks should include label/accelerator accuracy.

---

### `sources/desktop/gtk/docs/reference/gtk/images/gedit-shortcuts.ui`
- **Purpose:** Full GtkBuilder model of a `GtkShortcutsWindow` for docs/demo.
- **Important symbols/config:** `GtkShortcutsWindow id="shortcuts-gedit"` with `modal=1`; one `GtkShortcutsSection` (`section-name="shortcuts"`, `max-height=12`); groups: **Touchpad gestures**, **Documents**, **Find and Replace**, **Tools**, **Miscellaneous**; includes gesture shortcut types and many accelerator strings (`<ctrl>N`, `<ctrl><Alt>Page_Down`, `F11`, etc.); titles marked `translatable="yes"`.
- **Dependencies:** GTK shortcuts widgets, accelerator parser, i18n tooling.
- **Integration role:** Canonical source for rendered shortcuts screenshots and likely for doc snippets.
- **Risks:** Accelerator syntax or shortcut-type tokens may break if GTK API names change; translations can alter layout height.
- **Study notes:** Strong fixture for testing shortcuts-window rendering breadth (gestures + keyboard + multiple groups).

---

### `sources/desktop/gtk/docs/reference/gtk/images/getting-started-app1.png`
- **Purpose:** Static screenshot used in “getting started” documentation flow.
- **Important symbols/config:** PNG (`IHDR` 304×341); metadata includes screenshot tooling/time tag.
- **Dependencies:** Docs image inclusion.
- **Integration role:** Tutorial/reference visual anchor.
- **Risks:** Tutorial screenshots can age quickly relative to current UI conventions.
- **Study notes:** Likely part of a sequence (`app1` naming); verify neighboring step images for consistency.

