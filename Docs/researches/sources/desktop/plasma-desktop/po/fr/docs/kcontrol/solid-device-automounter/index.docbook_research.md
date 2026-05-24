# Research: sources/desktop/plasma-desktop/po/fr/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012061-a0423c5de6bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/fr/docs/kcontrol/solid-device-automounter/index.docbook`

### Purpose
French DocBook user documentation for the KDE Plasma “Solid Device Automounter” system settings module.  
It explains global and per-device auto-mount behavior for removable media.

### Important symbols / configuration described
- Doc metadata:
  - `article id="solid-device-automounter"`
  - `lang="&language;"`
  - `<date>08-04-2021</date>`
  - `<releaseinfo>&plasma; 5.20</releaseinfo>`
- DocBook/translation entities:
  - DTD: `dtd/kdedbx45.dtd`
  - Entity toggles: `% addindex`, `% French`
  - Product/platform entities used inline: `&plasma;`, `&USB;`, `&pex;`
  - Translator entities: `&traducteurPierreBuard;`, `&traducteurXavierBesnard;`
- User-facing options documented:
  - Enable auto-mount of removable media.
  - Auto-mount only previously manually mounted devices (“remembered” devices).
  - Mount all removable media at login.
  - Mount removable media on attach/hotplug.
  - Per-device priority list (`Montage automatique`) overriding broad defaults.
  - “Forget device” action and its interaction with remembered-device mode.

### Dependencies
- KDE DocBook toolchain and KDE-specific DTD/entity resolution.
- Plasma automount feature semantics (the text describes behavior of the Solid automounter UI/settings).

### Integration role
- Lives under `po/fr/.../docs/...`: localized end-user help content, not runtime logic.
- Supports KDE Help/Documentation surfaces for French users configuring storage automounting.

### Risks / maintenance concerns
- Version drift risk: text is tied to Plasma `5.20`; current UI/behavior may differ in later Plasma versions.
- Translation quality/consistency risk:
  - Minor phrasing/grammar issues (e.g., “mémoriser” usage) could confuse intent.
  - Option labels must stay exactly aligned with UI strings; mismatch harms usability.
- Behavioral ambiguity risk around precedence between global toggles and per-device overrides if implementation changes.

### Study notes
- The precedence model is explicit: global “disable automount” is a hard stop; otherwise per-device entries can force automount for login/attach cases.
- “Remembered device” concept is central: simple connection without file access may not mark device as remembered.
- Good candidate for cross-check against current Plasma docs/UI labels during localization QA.

