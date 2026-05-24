# Research: sources/desktop/gtk/docs/reference/gtk/images/path-paintable-transition-light.webm

Source group: `group-010433-87f696da885e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/pagesetupdialog.png`
- **Purpose:** Rendered screenshot of the Page Setup dialog for GTK docs.
- **Important symbols/config:** Binary PNG asset (appears ~482×276 from header bytes).
- **Dependencies:** Paired with `pagesetupdialog.ui`; depends on GTK theme/runtime used when captured.
- **Integration role:** Display/media artifact in reference docs.
- **Risks/study notes:** Screenshot can drift from actual widget behavior/style across GTK/theme updates.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/pagesetupdialog.ui`
- **Purpose:** Minimal UI definition for a Page Setup dialog sample.
- **Important symbols/config:** `GtkPageSetupUnixDialog`, `title="Page Setup Dialog"`.
- **Dependencies:** GTK Unix print/page setup backend.
- **Integration role:** Likely source used to generate documentation screenshot/example.
- **Risks/study notes:** Platform-specific (`UnixDialog`) and may not match non-Unix behavior.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/panes-dark.png`
- **Purpose:** Dark-theme screenshot for Paned widget example.
- **Important symbols/config:** PNG asset (~259×160).
- **Dependencies:** `panes.ui` + dark theme rendering.
- **Integration role:** Theme variant in docs.
- **Risks/study notes:** Theme-dependent visuals can become stale.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/panes.png`
- **Purpose:** Light/default-theme screenshot for Paned widget example.
- **Important symbols/config:** PNG asset (~259×160).
- **Dependencies:** `panes.ui`.
- **Integration role:** Primary visual for Paned docs page.
- **Risks/study notes:** Must stay in sync with `panes-dark.png` and `.ui` behavior.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/panes.ui`
- **Purpose:** Demonstrates horizontal and vertical `GtkPaned`.
- **Important symbols/config:**  
  - `GtkWindow` with `decorated=0`, `resizable=0`, style class `nobackground`.  
  - Outer styled `GtkBox` (`shadow`, `background`, `frame`).  
  - Two `GtkPaned` widgets (vertical and horizontal), each `96x96`, each with two `GtkFrame` children.  
  - `resize-*`/`shrink-*` child properties set to `0`.  
  - Label text: “Horizontal and Vertical Panes”.
- **Dependencies:** GTK layout widgets and docs CSS style classes.
- **Integration role:** Source fixture for screenshot generation and docs sample.
- **Risks/study notes:** Uses fixed sizes; behavior may look different under HiDPI/scaling.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/password-entry-dark.png`
- **Purpose:** Dark-theme screenshot for password entry widget.
- **Important symbols/config:** PNG asset (~280×120).
- **Dependencies:** `password-entry.ui` + dark theme.
- **Integration role:** Docs visual variant.
- **Risks/study notes:** Visual-only; no interaction semantics encoded in image.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/password-entry.png`
- **Purpose:** Light/default-theme screenshot for password entry widget.
- **Important symbols/config:** PNG asset (~280×120).
- **Dependencies:** `password-entry.ui`.
- **Integration role:** Primary screenshot in docs.
- **Risks/study notes:** Should be regenerated if widget styling or defaults change.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/password-entry.ui`
- **Purpose:** UI fixture for `GtkPasswordEntry`.
- **Important symbols/config:**  
  - `GtkWindow` 280×120, undecorated/non-resizable.  
  - Styled frame container (`shadow`, `background`, `frame`).  
  - `GtkPasswordEntry` with `text="Entry"`, `show-peek-icon=1`, margins, `hexpand/vexpand`, centered vertically.
- **Dependencies:** GTK password entry widget and style classes.
- **Integration role:** Source for docs screenshot/demo.
- **Risks/study notes:** Static sample text; may not reflect localization/accessibility edge cases.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/path-paintable-animation-dark.webm`
- **Purpose:** Dark-theme animation demo for path-paintable behavior.
- **Important symbols/config:** WebM; embedded metadata indicates AV1 video and ~3.666s duration.
- **Dependencies:** Browser/player support for WebM/AV1.
- **Integration role:** Rich media in docs (animated demonstration).
- **Risks/study notes:** AV1 decode support/performance can vary across environments.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/path-paintable-animation-light.webm`
- **Purpose:** Light-theme animation demo counterpart.
- **Important symbols/config:** WebM; embedded metadata suggests AV1 and ~3.933s duration.
- **Dependencies:** Same playback stack as dark variant.
- **Integration role:** Theme-specific docs media.
- **Risks/study notes:** Small timing mismatch vs dark variant can complicate A/B comparisons.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/path-paintable-transition-dark.webm`
- **Purpose:** Dark-theme transition demo for path-paintable.
- **Important symbols/config:** WebM; embedded metadata suggests AV1 and ~16.419s duration.
- **Dependencies:** WebM/AV1 playback support.
- **Integration role:** Transition-focused docs media.
- **Risks/study notes:** Longer duration increases payload and loading sensitivity.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/path-paintable-transition-light.webm`
- **Purpose:** Light-theme transition demo counterpart.
- **Important symbols/config:** WebM; embedded metadata shows VP9 (`V_VP9`) and ~10.533s duration.
- **Dependencies:** VP9 playback support.
- **Integration role:** Light variant for transition docs.
- **Risks/study notes:** Codec mismatch (VP9 here vs AV1 in other videos) can produce inconsistent quality/perf.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/picture-dark.png`
- **Purpose:** Dark-theme screenshot for `GtkPicture` example.
- **Important symbols/config:** PNG asset (~280×120).
- **Dependencies:** `picture.ui` + dark theme + referenced paintable icon.
- **Integration role:** Docs visual variant.
- **Risks/study notes:** If icon theme changes, screenshot may no longer match runtime.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/picture.png`
- **Purpose:** Light/default-theme screenshot for `GtkPicture`.
- **Important symbols/config:** PNG asset (~280×120).
- **Dependencies:** `picture.ui`.
- **Integration role:** Primary docs screenshot.
- **Risks/study notes:** Visual drift risk from theme/icon updates.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/picture.ui`
- **Purpose:** Fixture showing a centered picture with caption.
- **Important symbols/config:**  
  - `GtkWindow` 280×120, undecorated/non-resizable.  
  - Styled frame container classes.  
  - `GtkPicture` with `paintable="applications-graphics.png"`, `can-shrink=1`, centered alignment.  
  - `GtkLabel` text “Picture”.
- **Dependencies:** GTK picture widget + paintable asset/icon availability.
- **Integration role:** Source for docs screenshot/demo.
- **Risks/study notes:** Hardcoded paintable name may fail if asset lookup differs.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/popover-dark.png`
- **Purpose:** Dark-theme screenshot of popover example.
- **Important symbols/config:** PNG asset (~306×300).
- **Dependencies:** `popover.ui` + theme.
- **Integration role:** Dark docs variant.
- **Risks/study notes:** Popover positioning/appearance can vary by compositor and CSS.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/popover.png`
- **Purpose:** Light/default-theme screenshot of popover example.
- **Important symbols/config:** PNG asset (~259×262).
- **Dependencies:** `popover.ui`.
- **Integration role:** Main screenshot for popover docs.
- **Risks/study notes:** Size differs from dark variant; verify this is intentional.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/popover.ui`
- **Purpose:** Minimal `GtkPopover` fixture.
- **Important symbols/config:** `width-request=180`, `height-request=180`, `halign=center`, `autohide=0`, centered label “Popover”.
- **Dependencies:** GTK popover widget behavior.
- **Integration role:** Source fixture for screenshot/example.
- **Risks/study notes:** `autohide=0` is non-default usage and may not represent typical app behavior.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/printdialog-dark.png`
- **Purpose:** Dark-theme screenshot of print dialog.
- **Important symbols/config:** PNG asset (~757×535).
- **Dependencies:** `printdialog.ui` and platform print backend/theme.
- **Integration role:** Dark docs variant.
- **Risks/study notes:** Print UI is highly platform/backend dependent; image may age quickly.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/printdialog.png`
- **Purpose:** Light/default-theme screenshot of print dialog.
- **Important symbols/config:** PNG asset (~757×535).
- **Dependencies:** `printdialog.ui`.
- **Integration role:** Primary docs screenshot.
- **Risks/study notes:** Should be regenerated alongside dark variant to avoid mismatch.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/printdialog.ui`
- **Purpose:** Fixture for Unix print dialog sample.
- **Important symbols/config:** `GtkPrintUnixDialog`, `default-width=505`, `default-height=305`, `title="Print Dialog"`.
- **Dependencies:** GTK print subsystem (`UnixDialog`).
- **Integration role:** Source for docs capture/demo.
- **Risks/study notes:** Unix-specific class limits portability and cross-platform parity.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/progressbar-dark.png`
- **Purpose:** Dark-theme screenshot for progress bar example.
- **Important symbols/config:** PNG asset (~280×120).
- **Dependencies:** `progressbar.ui` + dark theme.
- **Integration role:** Theme variant in docs.
- **Risks/study notes:** Static screenshot does not show animated/indeterminate states.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/progressbar.png`
- **Purpose:** Light/default-theme screenshot for progress bar example.
- **Important symbols/config:** PNG asset (~280×120).
- **Dependencies:** `progressbar.ui`.
- **Integration role:** Primary screenshot in docs.
- **Risks/study notes:** Must match configured `fraction` from `.ui`.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/progressbar.ui`
- **Purpose:** Fixture demonstrating `GtkProgressBar`.
- **Important symbols/config:**  
  - 280×120 undecorated/non-resizable window with styled frame.  
  - Vertical box containing `GtkProgressBar` with `fraction=0.5` and `hexpand=1`.  
  - Label text “Progress Bar”.
- **Dependencies:** GTK progress bar widget and style classes.
- **Integration role:** Screenshot/demo source.
- **Risks/study notes:** Only determinate 50% state is represented.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/radio-button-dark.png`
- **Purpose:** Dark-theme screenshot for radio-button style example.
- **Important symbols/config:** PNG asset (~280×120).
- **Dependencies:** `radio-button.ui` + dark theme.
- **Integration role:** Dark docs variant.
- **Risks/study notes:** Visual-only output can hide keyboard/focus/accessibility behavior.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/radio-button.png`
- **Purpose:** Light/default-theme screenshot for radio-button style example.
- **Important symbols/config:** PNG asset (~280×120).
- **Dependencies:** `radio-button.ui`.
- **Integration role:** Main docs screenshot.
- **Risks/study notes:** Keep in sync with dark variant and widget API changes.

### FILE: `sources/desktop/gtk/docs/reference/gtk/images/radio-button.ui`
- **Purpose:** Fixture showing grouped radio-like selection.
- **Important symbols/config:**  
  - 280×120 undecorated/non-resizable window and styled frame.  
  - Two `GtkCheckButton` widgets; first has `id="radio1"` and `active=1`.  
  - Second uses `<property name="group">radio1</property>` and `active=0`.  
  - Both labeled “Radio Button”.
- **Dependencies:** GTK4-style grouped `GtkCheckButton` behavior (radio semantics via `group`).
- **Integration role:** Source for docs screenshot/example.
- **Risks/study notes:** Uses check buttons as radio controls; developers may misread this as legacy `GtkRadioButton` usage.

