# Research: sources/desktop/kwin/po/ru/docs/kcontrol/kwinvirtualkeyboard/index.docbook

Source group: `group-011138-80890a93a3dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/kwinvirtualkeyboard/index.docbook`

### Purpose
Russian DocBook help page for the KWin System Settings module “Virtual Keyboard.”  
It explains that users can choose a virtual keyboard backend, or disable it, and that it auto-enables when no hardware keyboard is detected.

### Important Symbols / Configuration
- `<!DOCTYPE ... kdedbx45.dtd>`: KDE DocBook 4.5-based DTD binding.
- Entity toggles in internal subset:
  - `% addindex "IGNORE"` (index-generation control in KDE docs toolchain context).
  - `% Russian "INCLUDE"` with comment “change language only here” (language gating pattern).
- `<article id="kwinvirtualkeyboard" lang="&language;">`: module identity and locale binding via `&language;`.
- Metadata:
  - `<date>2021-04-27</date>`
  - `<releaseinfo>Plasma 5.22</releaseinfo>`
  - Russian translator credit in `<othercredit role="translator">`.
- User-facing options documented:
  - choose a virtual keyboard from list
  - choose `<guilabel>Нет</guilabel>` (“None”) to disable.

### Dependencies
- KDE documentation toolchain expecting `dtd/kdedbx45.dtd`.
- Shared entity definitions providing `&language;` and language include behavior.
- Runtime feature dependency described in text: relevant input method engines should be installed before using this module.
- External informational link: Wikipedia virtual keyboard article.

### Integration Role
- Localized (ru) documentation for the KWin virtual keyboard control module under System Settings (`kcontrol` docs tree).
- Connects UI behavior (auto-enable without hardware keyboard) to user guidance, reducing configuration ambiguity for Russian users.

### Risks / Gaps
- Staleness risk: release marker is Plasma 5.22 (2021); behavior/UI/backend list may have changed in later Plasma/KWin versions.
- External URL dependency (Wikipedia) may be unavailable/offline in some environments.
- Advice on installing input method engines is generic; no distro/backend-specific guidance in this page.

### Study Notes
- This file is documentation-only; no executable logic.
- Useful anchor points for cross-locale comparison:
  - `article id="kwinvirtualkeyboard"`
  - option label for disabling virtual keyboard (`Нет`)
  - statement about automatic activation when no physical keyboard is detected.
- For deeper research, compare this ru file with source/original locale doc to detect translation drift since Plasma 5.22.

