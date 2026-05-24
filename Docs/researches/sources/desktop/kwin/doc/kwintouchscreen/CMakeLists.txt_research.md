# Research: sources/desktop/kwin/doc/kwintouchscreen/CMakeLists.txt

Source group: `group-010926-ca81c247d33f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/doc/kwintouchscreen/CMakeLists.txt`

### Purpose
Defines installation/build hookup for the KWin touchscreen handbook documentation.

### Important symbols / configuration
- `kdoctools_create_handbook(index.docbook ...)`
  - Uses `index.docbook` as the source.
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en` installs under the English docs bundle path.
  - `SUBDIR kcontrol/kwintouchscreen` sets the handbook location namespace.

### Dependencies
- KDE doc tooling (`kdoctools`) must be available.
- `KDE_INSTALL_DOCBUNDLEDIR` must be defined by the KDE CMake environment.
- Requires `index.docbook` in the same directory.

### Integration role
This file is the bridge between raw DocBook content and packaged KDE help output, ensuring the touchscreen gesture docs appear in the expected Help/KHelpCenter path.

### Risks
- Hardcoded `/en` destination indicates English-only install path here; localization depends on external i18n/doc workflows.
- Wrong `SUBDIR` would break help URL/path resolution.

### Study notes
- For KDE docs, this pattern is minimal and standard: one DocBook entrypoint + `kdoctools_create_handbook`.
- Verify generated help path matches links such as `help:/kcontrol/...` used inside docs.

---

## FILE: `sources/desktop/kwin/doc/kwintouchscreen/index.docbook`

### Purpose
User-facing handbook page explaining touchscreen edge-swipe gesture configuration in KWin/System Settings.

### Important symbols / configuration
- DocBook article metadata:
  - `id="kwintouchscreen"`
  - `<title>Touchscreen Gestures</title>`
  - `<date>2021-04-10</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- DTD and entities:
  - KDE DocBook variant (`kdedbx45.dtd`)
  - Language entity toggle (`English "INCLUDE"`).
- Cross-module link:
  - `<ulink url="help:/kcontrol/kwineffects/index.html">` to Desktop Effects docs.

### Dependencies
- KDE DocBook toolchain/entity definitions (`&Mike.McBride;`, `&language;` etc.).
- Help target `kcontrol/kwineffects` documentation should exist for the link to resolve.
- Runtime behavior described depends on KWin effects configuration availability.

### Integration role
Documents how gesture edge assignments depend on enabled Desktop Effects, linking touchscreen configuration UX with the broader KWin effects subsystem.

### Risks
- Content/version drift: tagged for Plasma 5.20; behavior/UI may differ in newer Plasma.
- Link fragility if help path or module naming changes.
- Some wording is slightly awkward; translators/localizers may need careful interpretation.

### Study notes
- The doc encodes an implicit dependency chain: enabled effects -> context menu entries -> selectable edge actions.
- Useful for tracing user confusion reports where expected gesture actions are missing (likely disabled effects rather than touchscreen module bug).

