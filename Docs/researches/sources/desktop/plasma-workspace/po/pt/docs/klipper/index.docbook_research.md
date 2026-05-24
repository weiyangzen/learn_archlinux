# Research: sources/desktop/plasma-workspace/po/pt/docs/klipper/index.docbook

Source group: `group-012952-31330c9c1a21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt/docs/klipper/index.docbook`

- **Purpose**: Portuguese (`pt`) DocBook manual for KDE Plasma’s `klipper` clipboard manager, covering usage, actions, clipboard/selection behavior, configuration, shortcuts, and credits/licensing.
- **Important symbols/configuration**:
- XML/DocBook structure: `<book id="klipper" lang="&language;">`, `<chapter>`, `<sect1>`, `<sect2>`, `<variablelist>`.
- DTD + entities: `kdedbx45.dtd`, `&klipper;`, `&plasma;`, `&FDLNotice;`, `&underFDL;`, `&underGPL;`, translator/author entities.
- Locale gating in doctype subset: `% Portuguese "INCLUDE"` and `% addindex "IGNORE"`.
- Release metadata: `<date>2015-07-20</date>`, `<releaseinfo>Plasma 5.4</releaseinfo>`.
- Screenshot assets referenced: `screenshot.png`, `klipper-widget.png`, `klipper-application.png`.
- User-facing behavior described:
- Clipboard history UI in tray/widget/app modes.
- Regex-driven “actions” and MIME-based actions.
- Clipboard-selection sync/ignore modes for X11 selection vs clipboard.
- Keybindings called out (`Ctrl+Alt+X`, `Ctrl+Alt+R`, etc.).
- Command templating with `%s` substitution and escaped `\%s`.
- **Dependencies**:
- KDE DocBook toolchain + KDE entity catalogs for unresolved entities/macros.
- KDE Plasma/Klipper feature set alignment (manual content depends on runtime behavior).
- Qt regex reference (`QRegExp`) is explicitly documented.
- External links: KDE Bugzilla, Qt docs, maintainer/contact URLs.
- **Integration role in repo**:
- Part of `plasma-workspace` localization docs (`po/pt/docs/...`), likely consumed by KDE documentation build/install pipeline for localized help.
- Serves as end-user documentation, not executable source; still affects product quality via supportability and UX clarity.
- **Risks / quality concerns**:
- Temporal drift risk: document targets Plasma 5.4 (2015), may be outdated for current Klipper/Plasma behavior.
- Technical drift: references `QRegExp` and Qt4-era doc URLs while modern code may use newer regex APIs.
- Link rot risk from `http://` URLs and legacy domains.
- Terminology duplication/inconsistency risk: both “Ignorar as imagens” and “Apenas a selecção do texto” describe similar behavior.
- Security/usability nuance: `%s` command substitution is documented; if implementation changed, docs could understate command-injection safeguards.
- **Study notes**:
- If researching behavior vs implementation, cross-check these sections first: `actions`, `clipboard-modes`, `general-page`, `actions-page`.
- Verify whether documented shortcuts and settings names still exist in current UI.
- Confirm whether MIME-action toggles and WM_CLASS suppression logic still map to present config keys.
- Treat this file as authoritative for historical/translated UX wording, not for current architecture without code corroboration.

