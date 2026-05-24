# Research: sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwinvirtualkeyboard/index.docbook

Source group: `group-011125-5e8fa314e90a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwinvirtualkeyboard/index.docbook`

### Purpose
Brazilian Portuguese DocBook user documentation for the KWin/System Settings **Virtual Keyboard** module. It explains what the module does, when the virtual keyboard auto-activates, and how to choose a keyboard provider or disable it.

### Important symbols / configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based DTD dependency.
- Entities:
  - `% Brazilian-Portuguese "INCLUDE"`: language-selection switch in header comment.
  - `lang="&language;"`: language resolved via entity chain.
- Metadata:
  - `id="kwinvirtualkeyboard"`, title `Teclado virtual`
  - `date 27/04/2021`, `releaseinfo Plasma 5.22`
  - Translator credit and keyword set for KDE/System Settings search/indexing.
- UI-facing term: `guilabel` **Nenhum** (None).

### Dependencies
- KDE documentation build toolchain that resolves `kdedbx45.dtd` and entities.
- Upstream/original module docs for synchronization (this is localized content under `po/pt_BR`).
- External informational link: Wikipedia virtual keyboard page.

### Integration role
This file is part of localized help content shown for the KWin virtual keyboard KCM (System Settings module). It provides end-user guidance, not runtime behavior.

### Risks / maintenance concerns
- Potential staleness: references Plasma 5.22 (2021); behavior/options may have changed.
- Terminology drift risk if UI strings (e.g., “Nenhum”) change in the module.
- External link dependency (Wikipedia URL stability/content language mismatch).
- Recommendation “install input method engines first” is generic and may be insufficient without distro-specific guidance.

### Study notes
- Compare against current English source for semantic drift before updating translation.
- Verify whether auto-enable conditions (“no physical keyboard detected”) still match current KWin behavior on modern hybrid devices.
- If this repo tracks newer Plasma, prioritize refreshing `date/releaseinfo` and option descriptions.

