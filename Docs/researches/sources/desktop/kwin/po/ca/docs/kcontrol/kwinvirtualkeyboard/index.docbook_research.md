# Research: sources/desktop/kwin/po/ca/docs/kcontrol/kwinvirtualkeyboard/index.docbook

Source group: `group-010971-75ccfcddacf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/po/ca/docs/kcontrol/kwinvirtualkeyboard/index.docbook`

**Purpose**
- Catalan DocBook page for KDE System Settings module “Virtual Keyboard” (`kwinvirtualkeyboard`).
- User-facing documentation explaining selection/disablement of virtual keyboard and auto-enable behavior when no hardware keyboard is detected.

**Important symbols / configuration**
- DocBook root: `<article id="kwinvirtualkeyboard" lang="&language;">`.
- DTD/Entity setup:
  - `<!DOCTYPE ... kdedbx45.dtd ...>`
  - `% Catalan "INCLUDE"` indicates Catalan localization variant.
- Metadata:
  - Title: `Teclat virtual`
  - Date: `27 d'abril de 2021`
  - Release: `Plasma 5.22`
  - Author + translator entity (`&traductor.Antoni.Bella;`).
- UI semantics in text:
  - Option `<guilabel>Cap</guilabel>` maps to “None” (disable virtual keyboard).
  - External explanatory link via `<ulink>` to Wikipedia article on virtual keyboards.

**Dependencies**
- KDE DocBook toolchain and KDE DTD (`kdedbx45.dtd`).
- Localization entity definitions (e.g., `&language;`, translator entity) from surrounding PO/docs build system.
- Runtime concept dependency mentioned in content: input method engines should be installed before using the module.

**Integration role**
- Part of localized KWin/KCM documentation tree (`kcontrol/kwinvirtualkeyboard`).
- Serves as Catalan help content tied to Plasma System Settings virtual keyboard KCM.
- Complements UI behavior documentation rather than implementing behavior.

**Risks / maintenance concerns**
- Potential staleness: content references Plasma `5.22` (dated 2021), may diverge from newer Plasma UI/options.
- External link dependency (`wikipedia`) may change or be unavailable.
- Entity-based localization wiring can break if translator/language entities are missing in build context.

**Study notes**
- This file is documentation-only; no executable logic.
- Key behavior documented: auto-enable virtual keyboard when no hardware keyboard is detected.
- If reviewing cross-locale consistency, compare this text with source-language docbook for drift in option names and recommended prerequisites.

