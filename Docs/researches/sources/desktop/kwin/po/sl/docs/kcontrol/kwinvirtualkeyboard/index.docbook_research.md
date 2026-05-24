# Research: sources/desktop/kwin/po/sl/docs/kcontrol/kwinvirtualkeyboard/index.docbook

Source group: `group-011162-0410e0e6dd7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/sl/docs/kcontrol/kwinvirtualkeyboard/index.docbook`

**Purpose**
- Slovenian DocBook help page for the KWin/System Settings “Virtual Keyboard” module.
- Explains user-facing behavior: choose a virtual keyboard backend, or disable it (`Brez` / None), and notes auto-enable when no hardware keyboard is detected.

**Important symbols / configuration**
- Root element: `<article id="kwinvirtualkeyboard" lang="&language;">`.
- DTD declaration: KDE DocBook 4.5 variant via `dtd/kdedbx45.dtd`.
- Entity controls in DOCTYPE:
- `% addindex "IGNORE"` (index generation toggle).
- `% Slovenian "INCLUDE"` with comment indicating language switch point.
- Metadata fields used by doc tooling:
- `<date>27.04.2021</date>`
- `<releaseinfo>Plasma 5.22</releaseinfo>`
- `<keywordset>` with KDE/System Settings/virtual keyboard terms.
- Credits include original author and Slovenian translator.

**Dependencies**
- KDE documentation toolchain supporting this DocBook variant and entity conventions.
- Localization infrastructure under `po/sl/...` for Slovenian docs.
- External informational link: Wikipedia virtual keyboard URL.
- Runtime concept dependency mentioned in text: input method engines should be installed.

**Integration role**
- Acts as localized end-user documentation for the KCM tied to virtual keyboard configuration in KWin/Plasma settings.
- Likely packaged/compiled with other KDE help docs and surfaced contextually from the module help action.

**Risks**
- Version drift: content is stamped for Plasma 5.22 and may lag current behavior/UI.
- Translation drift against upstream source could cause mismatched labels or guidance.
- External URL dependency may become stale or unavailable.
- Wording around “input method engines” may age as backend recommendations change.

**Study notes**
- Compare with the upstream English doc for parity and outdated instructions.
- Verify whether current Plasma versions still use the same option naming and auto-enable behavior.
- Check neighboring locale files for consistent terminology of “virtual keyboard” and “input method engine.”

