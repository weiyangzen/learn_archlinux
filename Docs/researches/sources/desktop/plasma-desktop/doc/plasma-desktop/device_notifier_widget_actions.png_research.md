# Research: sources/desktop/plasma-desktop/doc/plasma-desktop/device_notifier_widget_actions.png

Source group: `group-011813-117443a8551c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/device_notifier_widget.png`
- **Purpose**: PNG screenshot asset for the Device Notifier section of the Plasma handbook.
- **Important symbols/config**: Referenced in `index.docbook` as `<imagedata fileref="device_notifier_widget.png" format="PNG"/>` under section `id="device-notifier"`.
- **Dependencies**: DocBook rendering pipeline must resolve relative image paths in the same directory.
- **Integration role**: Provides the first visual example when describing how Device Notifier appears after media insertion.
- **Risks / study notes**: Binary-only input here; semantic meaning depends entirely on nearby prose in `index.docbook`.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/device_notifier_widget_actions.png`
- **Purpose**: Companion PNG showing expanded device actions in Device Notifier.
- **Important symbols/config**: Referenced in `index.docbook` in the same `device-notifier` section via `fileref="device_notifier_widget_actions.png"`.
- **Dependencies**: Same DocBook image lookup behavior and PNG support.
- **Integration role**: Supports text explaining click-to-expand action lists and mount/eject behavior.
- **Risks / study notes**: No embedded textual metadata visible in dump; documentation clarity relies on adjacent paragraphs.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/folder-view.png`
- **Purpose**: Screenshot for the Folder View widget documentation.
- **Important symbols/config**: Bound in `index.docbook` section `id="folder-view"` using `fileref="folder-view.png"`.
- **Dependencies**: DocBook mediaobject handling.
- **Integration role**: Visual anchor for folder-view behavior/configuration text.
- **Risks / study notes**: If UI changed across Plasma versions, screenshot may drift from current behavior.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/index.docbook`
- **Purpose**: Primary handbook source for Plasma Desktop (`book id="plasma-desktop"`).
- **Important symbols/config**:
  - DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` (`kdedbx45.dtd`).
  - Entities: `kappname`, `package`, `%English`, etc.
  - Metadata: `<date>2021-07-23</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
  - Major IDs: `panel-launcher`, `panel-taskbar`, `device-notifier`, `krunner`, `folder-view`, `shortcuts`, etc.
  - Image-map wiring via `<areaspec>` and `<area linkends=... coords=...>`.
- **Dependencies**:
  - KDE DocBook entity set (`&plasma;`, `&kde;`, `&systemsettings;`, `&krunner;`, `&underFDL;`).
  - All PNG assets referenced by `fileref`.
  - KDE help URLs (`help:/kcontrol/...`) for Device Actions/Removable Devices.
- **Integration role**: Central narrative and structure tying screenshots, sections, and cross-links into generated handbook/help output.
- **Risks / study notes**:
  - Version metadata appears old relative to current Plasma generations.
  - Shortcut table includes potentially overlapping usage of `Meta+Tab` (Next Activity / Open Activities panel), worth verification.
  - Several commented `FIXME` and disabled image-map areas indicate incomplete/legacy maintenance spots.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/krunner-configure.png`
- **Purpose**: Small icon/screenshot used in KRunner configuration explanation.
- **Important symbols/config**: Inline mediaobject in `krunner` section: `fileref="krunner-configure.png"`.
- **Dependencies**: Inline image support in DocBook output.
- **Integration role**: Visual cue for “open KRunner settings” button in prose.
- **Risks / study notes**: Tiny asset; can become unclear on high-DPI/help themes if not scaled well.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/krunner-desktop-actions.png`
- **Purpose**: Screenshot illustrating KRunner “Desktop Actions”.
- **Important symbols/config**: Referenced in `krunner` section as `fileref="krunner-desktop-actions.png"`.
- **Dependencies**: Standard PNG inclusion.
- **Integration role**: Evidence/example for text describing action entries like Incognito/Compose/Spectacle actions.
- **Risks / study notes**: Feature examples may age as app-provided actions change.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/krunner.png`
- **Purpose**: Main KRunner dialog screenshot.
- **Important symbols/config**: Referenced in `krunner` section via `fileref="krunner.png"`.
- **Dependencies**: DocBook image embedding.
- **Integration role**: Primary visual reference for invocation and match-navigation text.
- **Risks / study notes**: UI layout likely version-sensitive; should be checked against current Plasma if refreshing docs.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/panel-settings.png`
- **Purpose**: Screenshot for “Panel Toolbox” / panel controller configuration.
- **Important symbols/config**: Referenced in section `id="panel-toolbox"` as `fileref="panel-settings.png"`.
- **Dependencies**: Same asset pipeline.
- **Integration role**: Supports explanation of resize/reposition/alignment controls.
- **Risks / study notes**: Panel editing UI changed over major Plasma iterations; screenshot can become misleading.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/remove.png`
- **Purpose**: Small icon used in KRunner history removal instructions.
- **Important symbols/config**: Inline mediaobject in KRunner section with `fileref="remove.png"`.
- **Dependencies**: Inline icon rendering.
- **Integration role**: Marks the specific UI affordance for deleting single history entries.
- **Risks / study notes**: If iconography changes, prose remains valid but visual cue may mismatch.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/system-tray-settings.png`
- **Purpose**: Screenshot of System Tray settings dialog.
- **Important symbols/config**: Referenced in section `id="panel-system-tray"` as `fileref="system-tray-settings.png"`.
- **Dependencies**: PNG mediaobject inclusion.
- **Integration role**: Demonstrates configuration surface for tray item visibility/display.
- **Risks / study notes**: Settings UI is often reorganized; screenshot drift risk is moderate-high.

### FILE: `sources/desktop/plasma-desktop/doc/plasma-desktop/system-tray-up-arrow.png`
- **Purpose**: Small arrow icon used in Hidden Items explanation.
- **Important symbols/config**: Inline mediaobject in `id="panel-hidden"` text (`fileref="system-tray-up-arrow.png"`).
- **Dependencies**: Inline icon support.
- **Integration role**: Identifies the tray expander control users should click.
- **Risks / study notes**: Symbol may differ by theme/version; text should avoid over-specific visual assumptions.

