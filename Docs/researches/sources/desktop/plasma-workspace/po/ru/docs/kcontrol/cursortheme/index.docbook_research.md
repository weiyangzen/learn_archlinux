# Research: sources/desktop/plasma-workspace/po/ru/docs/kcontrol/cursortheme/index.docbook

Source group: `group-012980-6b94766f1ec6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/cursortheme/index.docbook`

### Purpose
Russian DocBook user documentation for KDE Plasma System Settings module **“Cursor Theme”**.  
It explains:
- cursor theme selection/installation/removal,
- cursor size selection (when supported by theme),
- launch feedback animation behavior and options.

### Important symbols/configuration
- Doc type and DTD:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
- Entity toggles:
  - `<!ENTITY % addindex "IGNORE">`
  - `<!ENTITY % Russian "INCLUDE">` (language switch marker in this translation template style)
- Root metadata:
  - `<article id="cursortheme" lang="&language;">`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
  - `<date>29 января 2023 г.</date>`
- Section IDs used as anchors:
  - `cursorthemes`, `cursorthememanagement`, `cursorsize`, `lauchfeedback` (note spelling).
- UI labels are encoded as `<guilabel>` and are key for translator/UI-string consistency.

### Dependencies
- XML/DocBook toolchain with KDE DTD support (`kdedbx45.dtd`).
- Shared entities (e.g., `&language;`, `&plasma;`, author entities like `&Mike.McBride;`).
- Image assets referenced by filename:
  - `main.png`, `get-new-stuff.png`, `cursor-size.png`, `launch-feedback.png`
- External/help links:
  - KDE UserBase URL for creating cursor themes.
  - `help:/plasma-desktop/panel.html` internal KDE help target.

### Integration role
- Part of localized KDE docs under `po/ru`, feeding Help Center/System Settings documentation output.
- Connects UI behavior to user-facing guidance, especially around launch feedback options and task manager interaction.

### Risks
- Anchor typo risk: `id="lauchfeedback"` may be intentional legacy, but can confuse maintainers and cross-references.
- Version drift: content tied to **Plasma 5.27** may age as UI/options change.
- Link rot risk for external UserBase URL.
- Screenshot/UI mismatch risk if visuals or labels changed after translation update.
- Feature-availability caveat (“not available on some systems”) is broad and may reduce support clarity.

### Study notes
- This file is descriptive docs, not implementation logic.
- For behavior tracing, correlate terms here with the actual module UI and launch-feedback settings backend.
- If auditing localization quality, focus on `guilabel` accuracy and consistency with current Russian UI strings.

