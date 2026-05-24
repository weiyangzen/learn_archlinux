# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/mouse/index.docbook

Source group: `group-012345-e883753c2a8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/mouse/index.docbook`

- **Purpose**
  - Turkish DocBook help page for KDE Plasma System Settings mouse/pointer module.
  - Explains user-facing behavior for pointer-device settings (mouse/trackball/touchpad-like devices).

- **Important symbols / configuration**
  - `<!DOCTYPE ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based DTD dependency.
  - Entity toggles:
    - `% Turkish "INCLUDE"` indicates language-specific include path behavior.
    - `% addindex "IGNORE"` disables index additions in this doc context.
  - `<article id="mouse" lang="&language;">`: module anchor/id and language binding via entity.
  - Metadata: `<date>2021‒04‒06</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`, translator credit.
  - Key UI labels documented: left-handed mode, middle-click emulation, pointer speed, acceleration mode, reverse scrolling.
  - Cross-module link: `help:/kcontrol/workspaceoptions/index.html` for single/double-click behavior note.

- **Dependencies**
  - KDE documentation toolchain that resolves shared entities (`&systemsettings;`, `&MMB;`, `&plasma;`, `&language;`).
  - KDE help URL scheme (`help:/...`) and target module docs (`workspaceoptions`).

- **Integration role**
  - Acts as localized end-user documentation paired with Plasma mouse settings UI.
  - Provides string-level semantic mapping for options likely shown in System Settings.

- **Risks / maintenance concerns**
  - Potential **UI-doc drift** if labels/behavior changed after Plasma 5.21.
  - Version note references Plasma 5.13 inside a 5.21 document; could confuse readers if not still valid.
  - Heavy entity indirection means broken shared entity definitions can break rendering or unresolved terms.

- **Study notes**
  - Useful file for tracing Turkish terminology of mouse settings and ensuring UI translation consistency.
  - Verify linked `workspaceoptions` doc still exists and matches current module naming/location.
  - If auditing docs, compare each `<guilabel>` against actual current settings panel labels.

